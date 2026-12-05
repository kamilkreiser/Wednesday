using MpsCalc.Import.Tests.Synthetic;
using Xunit.Abstractions;

namespace MpsCalc.Import.Tests;

// G1 gate B2632 probe (scratch only): I3's book at base, and I4's mixed book's A3 half at base.
public class GateB2632BaseImportI3Probe(ITestOutputHelper output)
{
    [Fact]
    public void G2632_base_I3_book()
    {
        string dir = Path.Combine(Path.GetTempPath(), "g2632-" + Guid.NewGuid().ToString("N"));
        var (s, h) = SyntheticBooks.Save(dir, w => w["Price List"].Text("I5", "Platinum").Text("J5", "Ten to nineteen"));
        var r = PriceBookImporter.Import(SyntheticBooks.Map(), s, h, ImporterTests.Options());
        output.WriteLine($"GATE base I3 succeeded={r.Succeeded} blocking=" + string.Join(";", r.Issues.Where(i => i.Severity == ImportSeverity.Blocking).Select(i => $"{i.Code}@{i.Location}")));
    }
}
