using MpsCalc.Engine.Calculation;
using MpsCalc.Engine.Currency;
using MpsCalc.Engine.Input;
using MpsCalc.Engine.Reference;
using Xunit.Abstractions;

namespace MpsCalc.Engine.Tests;

// G1 gate B2632 probe (scratch only, never committed): base-side guard values, written independently of the seat's cells.
public class GateB2632BaseEngineProbe(ITestOutputHelper output)
{
    private static QuoteAssumptions Assumptions() =>
        new(CurrencyCode.Aud, 60, 0m, 0.3m, TaxRule.AuGst(0.1m), 0m, ServiceCostAssumptions.Zero, Synthetic.Today);

    [Fact]
    public void G2632_base_three_tier_hash_and_tiers()
    {
        var input = new QuoteInput(Assumptions(), [new FleetLine(1, Synthetic.A4Mono, 12m, 1000m, 0m)], [], []);
        string h = QuoteCalculator.Release1.Calculate(input, Synthetic.Books()).InputHash;
        output.WriteLine($"GATE base hash {h}");
        string[] pools = ["P9", "P10", "P20", "P40"];
        var devices = pools.Select((p, i) => new DeviceRecord($"G-{i}", $"g{i}", "G", PaperFormat.A4, PrintType.Mono, p, 1000m + i, 900m + i, 800m + i, 0m, 0m, "OK")).ToList();
        var books = new ReferenceData(Synthetic.DeviceSource(), devices, Synthetic.OptionSource(), [], Synthetic.SoftwareSource(), []);
        decimal[] qty = [9m, 10m, 20m, 40m];
        var r = QuoteCalculator.Release1.Calculate(new QuoteInput(Assumptions(), [.. qty.Select((q, i) => new FleetLine(i + 1, $"G-{i}", q, 0m, 0m))], [], []), books);
        output.WriteLine("GATE base tiers " + string.Join(",", r.Lines.OrderBy(l => l.LineNumber).Select(l => $"{l.AppliedTier}:{l.HardwareCostPerDevice}")));
        // A purchase hash at base too.
        var sec = new PurchaseSection("a", "a", SectionClass.Office, 0.25m, 0m);
        var pin = new PurchaseQuoteInput(Assumptions(), [sec], [new PurchaseLine(1, "a", CatalogueKeys.Device(Synthetic.A4Mono), null, 12)], [], []);
        var pr = QuoteCalculator.Release1.CalculatePurchase(pin, Synthetic.Books(), new PurchaseCatalogue(Synthetic.Books(), CatalogueOverlay.Empty));
        output.WriteLine($"GATE base purchase hash {pr.InputHash} priced {pr.Priced} cost {pr.Purchase?.Lines[0].UnitCost}");
        output.WriteLine($"GATE base versions {QuoteCalculator.EngineVersion} {QuoteCalculator.PurchaseEngineVersion}");
    }
}
