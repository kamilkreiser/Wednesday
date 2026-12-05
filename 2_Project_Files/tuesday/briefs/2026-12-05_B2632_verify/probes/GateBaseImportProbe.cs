using MpsCalc.Import.Store;
using MpsCalc.Import.Tests.Synthetic;
using Xunit.Abstractions;

namespace MpsCalc.Import.Tests;

// G1 gate B2632 probe (scratch only): base's own three-tier synthetic document bytes, written to the gate's scratch.
public class GateB2632BaseImportProbe(ITestOutputHelper output)
{
    [Fact]
    public void G2632_base_three_tier_document_bytes()
    {
        string dir = Path.Combine(Path.GetTempPath(), "g2632-" + Guid.NewGuid().ToString("N"));
        var (s, h) = SyntheticBooks.Save(dir);
        var r = PriceBookImporter.Import(SyntheticBooks.Map(), s, h, ImporterTests.Options());
        Assert.True(r.Succeeded);
        string outPath = Environment.GetEnvironmentVariable("G2632_OUT")!;
        ReferenceStore.Save(r.Document!, outPath);
        output.WriteLine($"GATE wrote {outPath} {new FileInfo(outPath).Length}");
    }
}
