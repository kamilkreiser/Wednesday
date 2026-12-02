using System.Diagnostics;
using System.Net;
using System.Text.Json.Nodes;
using MpsCalc.Api.Quotes;
using MpsCalc.Api.Tests.Infrastructure;

namespace MpsCalc.Api.Tests;

/// <summary>
/// Brief B09 task 5 (acceptance B8): quotes, versions, calculations and snapshots survive a restart; a tampered snapshot is
/// refused at load and logged; a path git would track (or outside <c>.local/</c>, or through a symbolic link) refuses the
/// start; directories are 0700 and files 0600. Each test works in its own temporary git repository, never the project's.
/// </summary>
public sealed class QuotePersistenceTests : IDisposable
{
    private readonly string _repo;

    public QuotePersistenceTests()
    {
        _repo = Path.Combine(Path.GetTempPath(), $"mpscalc-b09-{Guid.NewGuid():N}");
        Directory.CreateDirectory(_repo);
        _repo = new DirectoryInfo(_repo).ResolveLinkTarget(returnFinalTarget: true)?.FullName ?? _repo;
        Git("init", "-q");
        File.WriteAllText(Path.Combine(_repo, ".gitignore"), ".local/\n");
    }

    public void Dispose()
    {
        // The test's own temporary repository (created above), never a project file.
        Directory.Delete(_repo, recursive: true);
    }

    private string StorePath => Path.Combine(_repo, ".local", "quotes");

    private void Git(params string[] args)
    {
        var psi = new ProcessStartInfo("git") { WorkingDirectory = _repo, RedirectStandardOutput = true, RedirectStandardError = true };
        foreach (var key in psi.Environment.Keys.Where(k => k.StartsWith("GIT_", StringComparison.OrdinalIgnoreCase)).ToList())
        {
            psi.Environment.Remove(key);
        }
        foreach (var a in args)
        {
            psi.ArgumentList.Add(a);
        }
        using var p = Process.Start(psi)!;
        p.WaitForExit();
        Assert.Equal(0, p.ExitCode);
    }

    private static object Draft(string quoteRef) => new
    {
        quoteRef,
        customer = "Demo customer: persistence",
        assumptions = new { currency = "AUD", termMonths = 36, annualFinanceRate = 0.08m, taxRate = 0.1m, annualEscalation = 0m },
        fleet = new object[] { new { lineNumber = 1, deviceSku = SyntheticSources.Mono, quantity = 2m, monoPagesPerDeviceMonth = 1000m, colourPagesPerDeviceMonth = 0m } },
    };

    /// <summary>Creates a draft (calculated) and an approved quote; returns their ids and the approved snapshot id.</summary>
    private static async Task<(string Draft, string Approved, string SnapshotId)> Seed(ApiHost host)
    {
        var seller = host.As("seller@example.test", "Seller", "internal-metrics");
        var (_, d) = await seller.Post("/api/v1/quotes", Draft("Q-PERSIST-D"));
        string draftId = d.GetProperty("quoteId").GetString()!;
        await seller.Post($"/api/v1/quotes/{draftId}/calculate", new { revision = 1 });

        var (_, a) = await seller.Post("/api/v1/quotes", Draft("Q-PERSIST-A"));
        string approvedId = a.GetProperty("quoteId").GetString()!;
        var (_, calc) = await seller.Post($"/api/v1/quotes/{approvedId}/calculate", new { revision = 1 });
        var (rs, _) = await seller.Post($"/api/v1/quotes/{approvedId}/submit", new { revision = 1, calculationId = calc.GetProperty("calculationId").GetString() });
        Assert.Equal(HttpStatusCode.OK, rs.StatusCode);
        var (ra, ap) = await host.As("approver@example.test", "Approver", "internal-metrics").Post($"/api/v1/quotes/{approvedId}/approve");
        Assert.Equal(HttpStatusCode.OK, ra.StatusCode);
        return (draftId, approvedId, ap.GetProperty("approvedSnapshotId").GetString()!);
    }

    private static async Task<Dictionary<string, string>> Reads(ApiHost host, string draftId, string approvedId, string snapId)
    {
        var c = host.As("analyst@example.test", "Seller,Approver", "internal-metrics");
        var reads = new Dictionary<string, string>();
        foreach (string path in new[]
        {
            "/api/v1/quotes", $"/api/v1/quotes/{draftId}", $"/api/v1/quotes/{approvedId}", $"/api/v1/snapshots/{snapId}",
            $"/api/v1/quotes/{draftId}/proposal", $"/api/v1/quotes/{approvedId}/proposal",
        })
        {
            var (r, b) = await c.Get(path);
            Assert.True(r.StatusCode == HttpStatusCode.OK, $"{path}: {r.StatusCode}");
            reads[path] = b.GetRawText();
        }
        return reads;
    }

    [Fact]
    public async Task A_restart_keeps_quotes_versions_calculations_and_snapshots()
    {
        Dictionary<string, string> before;
        (string Draft, string Approved, string SnapshotId) ids;
        using (var first = new ApiHost { QuoteStorePath = StorePath })
        {
            ids = await Seed(first);
            first.Clock.Now = first.Clock.Now.AddMinutes(5); // B37 K-4: a proposal GET that set updatedAt to "now" must show below
            await Reads(first, ids.Draft, ids.Approved, ids.SnapshotId); // MPSCALC-237: its non-draft print issues the approved quote (status Issued); compare from here
            before = await Reads(first, ids.Draft, ids.Approved, ids.SnapshotId);
        }
        using var second = new ApiHost { QuoteStorePath = StorePath };
        var after = await Reads(second, ids.Draft, ids.Approved, ids.SnapshotId);
        // B35 item 5: a proposal GET records a proposal-generated event, so the first Reads' two proposal GETs (made after its
        // quote GETs) add exactly one event to each quote. The events must otherwise be equal, and everything else identical.
        foreach (string path in new[] { $"/api/v1/quotes/{ids.Draft}", $"/api/v1/quotes/{ids.Approved}" })
        {
            var b = JsonNode.Parse(before[path])!.AsObject();
            var a = JsonNode.Parse(after[path])!.AsObject();
            var be = b["lifecycleEvents"]!.AsArray();
            var ae = a["lifecycleEvents"]!.AsArray();
            Assert.Equal(be.Count + 1, ae.Count);
            Assert.Equal(be.ToJsonString(), new JsonArray([.. ae.Take(be.Count).Select(x => x!.DeepClone())]).ToJsonString());
            Assert.Equal("proposal-generated", ae[^1]!["kind"]!.GetValue<string>());
            b.Remove("lifecycleEvents");
            a.Remove("lifecycleEvents");
            before[path] = b.ToJsonString();
            after[path] = a.ToJsonString();
        }
        Assert.Equal(before, after);

        // The restarted store keeps working: the draft can still be submitted with its persisted calculation id.
        var seller = second.As("seller@example.test", "Seller", "internal-metrics");
        var (_, q) = await seller.Get($"/api/v1/quotes/{ids.Draft}");
        var (rs, _) = await seller.Post($"/api/v1/quotes/{ids.Draft}/submit", new { revision = q.GetProperty("revision").GetInt32(), calculationId = q.GetProperty("latestCalculationId").GetString() });
        Assert.Equal(HttpStatusCode.OK, rs.StatusCode);
    }

    [Fact]
    public async Task B35_lifecycle_events_survive_a_restart_and_keep_their_sequence()
    {
        (string Draft, string Approved, string SnapshotId) ids;
        string before;
        var analyst = (ApiHost h) => h.As("analyst@example.test", "Seller,Approver", "internal-metrics");
        using (var first = new ApiHost { QuoteStorePath = StorePath })
        {
            ids = await Seed(first);
            var (_, q) = await analyst(first).Get($"/api/v1/quotes/{ids.Approved}");
            before = q.GetProperty("lifecycleEvents").GetRawText();
            Assert.Equal(4, q.GetProperty("lifecycleEvents").GetArrayLength()); // created, calculated, submitted, approved
        }
        using var second = new ApiHost { QuoteStorePath = StorePath };
        var (_, after) = await analyst(second).Get($"/api/v1/quotes/{ids.Approved}");
        Assert.Equal(before, after.GetProperty("lifecycleEvents").GetRawText());
        // The next event continues the sequence.
        var seller = second.As("seller@example.test", "Seller", "internal-metrics");
        var (rn, nv) = await seller.Post($"/api/v1/quotes/{ids.Approved}/new-version");
        Assert.Equal(HttpStatusCode.Created, rn.StatusCode);
        var last = nv.GetProperty("lifecycleEvents").EnumerateArray().Last();
        Assert.Equal((5, "new-version"), (last.GetProperty("sequence").GetInt32(), last.GetProperty("kind").GetString()));
    }

    [Fact]
    public async Task A_tampered_snapshot_is_refused_and_logged_and_its_quote_is_not_loaded()
    {
        (string Draft, string Approved, string SnapshotId) ids;
        using (var first = new ApiHost { QuoteStorePath = StorePath })
        {
            ids = await Seed(first);
        }
        string file = Path.Combine(StorePath, "snapshots", $"{ids.SnapshotId}.json");
        string text = File.ReadAllText(file);
        File.WriteAllText(file, text.Replace("Demo customer: persistence", "Demo customer: tampered", StringComparison.Ordinal));
        byte[] tampered = File.ReadAllBytes(file);

        using var second = new ApiHost { QuoteStorePath = StorePath };
        var c = second.As("analyst@example.test", "Seller,Approver", "internal-metrics");
        var (rsnap, _) = await c.Get($"/api/v1/snapshots/{ids.SnapshotId}");
        Assert.Equal(HttpStatusCode.NotFound, rsnap.StatusCode);
        var (rq, _) = await c.Get($"/api/v1/quotes/{ids.Approved}");
        Assert.Equal(HttpStatusCode.NotFound, rq.StatusCode);
        var (_, list) = await c.Get("/api/v1/quotes");
        Assert.Equal([ids.Draft], list.GetProperty("quotes").EnumerateArray().Select(x => x.GetProperty("quoteId").GetString()));
        lock (second.Logged)
        {
            Assert.Contains(second.Logged, m => m.StartsWith("Error: Snapshot file", StringComparison.Ordinal) && m.Contains(ids.SnapshotId, StringComparison.Ordinal) && m.Contains("does not match its checksum", StringComparison.Ordinal));
            Assert.Contains(second.Logged, m => m.StartsWith("Error: Quote file", StringComparison.Ordinal) && m.Contains(ids.Approved, StringComparison.Ordinal));
        }
        Assert.Equal(tampered, File.ReadAllBytes(file)); // refused, not repaired
    }

    [Fact]
    [System.Runtime.Versioning.UnsupportedOSPlatform("windows")] // POSIX modes; the project builds and runs on macOS/Linux
    public async Task Directories_are_0700_and_files_0600()
    {
        using (var host = new ApiHost { QuoteStorePath = StorePath })
        {
            await Seed(host);
        }
        const UnixFileMode Dir = UnixFileMode.UserRead | UnixFileMode.UserWrite | UnixFileMode.UserExecute;
        const UnixFileMode FileMode = UnixFileMode.UserRead | UnixFileMode.UserWrite;
        foreach (string d in new[] { Path.Combine(_repo, ".local"), StorePath, Path.Combine(StorePath, "quotes"), Path.Combine(StorePath, "snapshots") })
        {
            Assert.Equal(Dir, File.GetUnixFileMode(d));
        }
        var files = Directory.EnumerateFiles(StorePath, "*", SearchOption.AllDirectories).ToList();
        Assert.Equal(2 + 2 * 2, files.Count); // 2 quotes; 2 snapshots (submitted, approved), each with its checksum file
        Assert.All(files, f => Assert.Equal(FileMode, File.GetUnixFileMode(f)));
        Assert.DoesNotContain(files, f => Path.GetFileName(f).StartsWith('.')); // no temporary file left behind
    }

    [Fact]
    public void A_path_outside_local_is_refused()
    {
        var ex = Assert.Throws<InvalidOperationException>(() => QuotePersistence.Open(Path.Combine(_repo, "quotes"), _repo));
        Assert.Contains(".local", ex.Message, StringComparison.Ordinal);
    }

    [Fact]
    public void A_path_git_does_not_ignore_is_refused()
    {
        File.WriteAllText(Path.Combine(_repo, ".gitignore"), "");
        var ex = Assert.Throws<InvalidOperationException>(() => QuotePersistence.Open(StorePath, _repo));
        Assert.Contains("git does not ignore it", ex.Message, StringComparison.Ordinal);
    }

    [Fact]
    public void A_path_with_tracked_files_is_refused()
    {
        string dir = Path.Combine(_repo, ".local", "quotes");
        Directory.CreateDirectory(dir);
        File.WriteAllText(Path.Combine(dir, "readme.txt"), "tracked");
        Git("add", "-f", ".local/quotes/readme.txt");
        // Ignored by .gitignore, but a file inside it is tracked (force-added): refused.
        var ex = Assert.Throws<InvalidOperationException>(() => QuotePersistence.Open(dir, _repo));
        Assert.Contains("git tracks files inside it", ex.Message, StringComparison.Ordinal);
    }

    [Fact]
    public void A_symbolic_link_on_the_path_is_refused()
    {
        string elsewhere = Path.Combine(_repo, "elsewhere");
        Directory.CreateDirectory(elsewhere);
        Directory.CreateDirectory(Path.Combine(_repo, ".local"));
        Directory.CreateSymbolicLink(Path.Combine(_repo, ".local", "quotes"), elsewhere);
        var ex = Assert.Throws<InvalidOperationException>(() => QuotePersistence.Open(StorePath, _repo));
        Assert.Contains("symbolic link", ex.Message, StringComparison.Ordinal);
    }

    [Fact]
    public void A_path_outside_any_git_work_tree_is_refused()
    {
        string outside = Path.Combine(Path.GetTempPath(), $"mpscalc-b09-nogit-{Guid.NewGuid():N}");
        var ex = Assert.Throws<InvalidOperationException>(() => QuotePersistence.Open(Path.Combine(outside, ".local", "quotes"), outside));
        Assert.Contains("not inside a git work tree", ex.Message, StringComparison.Ordinal);
        Assert.False(Directory.Exists(outside)); // nothing created for a refused path
    }

    [Fact]
    public void An_empty_path_keeps_the_stores_in_memory()
    {
        Assert.Null(QuotePersistence.Open("", _repo).Files);
        Assert.Null(QuotePersistence.Open(null, _repo).Files);
    }

    [Fact]
    public void A_snapshot_file_is_never_replaced()
    {
        var store = QuotePersistence.Open(StorePath, _repo).Files!;
        var snap = new StoredSnapshot("snap_" + new string('a', 32), [1, 2, 3], "sha256:x");
        store.AddSnapshot(snap);
        Assert.ThrowsAny<IOException>(() => store.AddSnapshot(snap with { Content = [9] }));
        Assert.Equal([1, 2, 3], File.ReadAllBytes(Path.Combine(StorePath, "snapshots", $"{snap.SnapshotId}.json")));
    }

    [Fact]
    public void The_api_refuses_to_start_on_a_refused_path()
    {
        using var host = new ApiHost { QuoteStorePath = Path.Combine(_repo, "not-local") };
        var ex = Assert.ThrowsAny<Exception>(() => host.CreateClient());
        Assert.Contains("Start refused", ex.ToString(), StringComparison.Ordinal);
    }
}
