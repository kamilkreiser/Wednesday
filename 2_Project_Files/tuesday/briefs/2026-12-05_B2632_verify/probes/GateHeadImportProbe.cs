using MpsCalc.Engine.Reference;
using MpsCalc.Import.Store;
using MpsCalc.Import.Tests.Synthetic;
using Xunit.Abstractions;

namespace MpsCalc.Import.Tests;

// G1 gate B2632 probe (scratch only): importer header variants and the three-tier bytes against the gate's own base file.
public class GateB2632HeadImportProbe(ITestOutputHelper output)
{
    private static string Dir() => Path.Combine(Path.GetTempPath(), "g2632-" + Guid.NewGuid().ToString("N"));

    private string Two(string label, Action<XlsxWriter> tweak, bool left = false)
    {
        var (s, h) = SyntheticBooks.SaveTwoTier(Dir(), left, tweak);
        var r = PriceBookImporter.Import(SyntheticBooks.Map(), s, h, ImporterTests.Options());
        string res = r.Succeeded
            ? $"IMPORTED model={r.Document!.Devices.Version.TierModel} " + string.Join(",", r.Document.DeviceRows.OrderBy(d => d.Record.Sku).Select(d => $"{d.Record.Sku}:{d.Record.ScalePrice}/{d.Record.ScalePlusPrice}"))
            : "BLOCKED " + string.Join(";", r.Issues.Where(i => i.Severity == ImportSeverity.Blocking).Select(i => $"{i.Code}@{i.Location}"));
        output.WriteLine($"GATE {label}: {res}");
        return res;
    }

    private string Three(string label, Action<XlsxWriter> tweak)
    {
        var (s, h) = SyntheticBooks.Save(Dir(), tweak);
        var r = PriceBookImporter.Import(SyntheticBooks.Map(), s, h, ImporterTests.Options());
        string res = r.Succeeded
            ? $"IMPORTED model={r.Document!.Devices.Version.TierModel} " + string.Join(",", r.Document.DeviceRows.OrderBy(d => d.Record.Sku).Select(d => $"{d.Record.Sku}:{d.Record.CorePrice}/{d.Record.GrowthPrice}/{d.Record.ScalePrice}/{d.Record.ScalePlusPrice}"))
            : "BLOCKED " + string.Join(";", r.Issues.Where(i => i.Severity == ImportSeverity.Blocking).Select(i => $"{i.Code}@{i.Location}"));
        output.WriteLine($"GATE {label}: {res}");
        return res;
    }

    [Fact]
    public void G2632_head_header_variants()
    {
        Two("control two-tier", _ => { });
        Two("control two-tier, Plus left", _ => { }, left: true);
        foreach (var v in new[] { "Scale plus 40+", "SCALE PLUS 40+", "ScalePlus 40+", "Scale+ 40+", "Scale 40+", "Scale Plus\n40+", "  Scale   Plus 40+ ", "Scale Plus" })
        {
            Two($"both blocks J='{v.Replace("\n", "\\n")}'", w => { w["Price List"].Text("J5", v).Text("J20", v); });
            Two($"A4 block only J5='{v.Replace("\n", "\\n")}'", w => { w["Price List"].Text("J5", v); });
        }
        // Plus left, with a variant Plus header: Scale rule must not take the Plus column.
        Two("Plus left I='Scale plus 40+' both", w => { w["Price List"].Text("I5", "Scale plus 40+").Text("I20", "Scale plus 40+"); }, left: true);
        // A two-tier block with a stray extra 'Scale...' column LEFT of the real Scale column (in H, the description column header).
        Two("stray 'Scale note' header in H", w => { w["Price List"].Text("H5", "Scale note").Text("H20", "Scale note"); });
        // Three-tier book with an added 'Scale Plus 40+' header in L (beside Core/Grow/Scale).
        Three("three-tier + 'Scale Plus 40+' in M5", w => { w["Price List"].Text("M5", "Scale Plus 40+"); });
        // Model sheet variant header texts under a two-tier Price List.
        Two("model sheet SYN400 N7='Scale Plus 40+'", w => { w["SYN400"].Text("N7", "Scale Plus 40+"); });
        Two("model sheet SYN400 N7='Scale plus'", w => { w["SYN400"].Text("N7", "Scale plus"); });
        // Two-tier block with a blank Scale Plus cell for one device.
        Two("blank Scale Plus cell J7", w => { w["Price List"].Text("J7", ""); });
        Two("Scale Plus cell J7 = 0", w => { w["Price List"].Num("J7", 0m); });
    }

    [Fact]
    public void G2632_head_three_tier_bytes_vs_gate_base()
    {
        string dir = Dir();
        var (s, h) = SyntheticBooks.Save(dir);
        var r = PriceBookImporter.Import(SyntheticBooks.Map(), s, h, ImporterTests.Options());
        Assert.True(r.Succeeded);
        string outPath = Environment.GetEnvironmentVariable("G2632_OUT")!;
        ReferenceStore.Save(r.Document!, outPath);
        output.WriteLine($"GATE head wrote {outPath} {new FileInfo(outPath).Length}");
        var loaded = ReferenceStore.Load(Environment.GetEnvironmentVariable("G2632_BASE")!);
        output.WriteLine($"GATE base doc loads at head: model={loaded.Devices.Version.TierModel} devicesEqual={loaded.DeviceRows.Select(d => d.Record).SequenceEqual(r.Document!.DeviceRows.Select(d => d.Record))} optionsEqual={loaded.OptionRows.Select(o => o.Record).SequenceEqual(r.Document!.OptionRows.Select(o => o.Record))} versionEqual={loaded.Devices.Version == r.Document.Devices.Version}");
        output.WriteLine($"GATE lineage codes {string.Join(",", r.Document.Devices.Lineage.Select(n => n.Code))} | {string.Join(",", r.Document.Options.Lineage.Select(n => n.Code))}");
    }
}
