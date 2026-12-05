using MpsCalc.Engine.Calculation;
using MpsCalc.Engine.Currency;
using MpsCalc.Engine.Input;
using MpsCalc.Engine.Reference;
using MpsCalc.Engine.Results;
using Xunit.Abstractions;

namespace MpsCalc.Engine.Tests;

// G1 gate B2632 probe (scratch only, never committed): head-side reads, written independently of the seat's cells.
public class GateB2632HeadEngineProbe(ITestOutputHelper output)
{
    private static QuoteAssumptions Assumptions() =>
        new(CurrencyCode.Aud, 60, 0m, 0.3m, TaxRule.AuGst(0.1m), 0m, ServiceCostAssumptions.Zero, Synthetic.Today);

    private static SourceVersion Two(SourceVersion s) => s with { TierModel = TierModel.TwoTier };

    private static readonly DeviceRecord[] Devs =
    [
        new("GX", "gx", "G", PaperFormat.A4, PrintType.Mono, "GP1", 0m, 0m, 500m, 0m, 0m, "OK", 450m),
        new("GY", "gy", "G", PaperFormat.A4, PrintType.Mono, "GP2", 0m, 0m, 700m, 0m, 0m, "OK", 650m),
        new("GS", "gs", "G", PaperFormat.A4, PrintType.Mono, WorkbookRules.StandalonePool, 0m, 0m, 300m, 0m, 0m, "OK", 250m),
        new("GZ", "gz", "G", PaperFormat.A4, PrintType.Mono, "GP3", 0m, 0m, 800m, 0m, 0m, "OK", 0m),
    ];

    private static readonly DeviceOptionRecord[] Opts =
    [
        new("GX", "OPT-NOPLUS", "option with no Scale Plus cell", SourcePrice.Blank, SourcePrice.Blank, SourcePrice.Of(20m), null),
        new("GX", "OPT-PLUS", "option with both", SourcePrice.Blank, SourcePrice.Blank, SourcePrice.Of(20m), null, SourcePrice.Of(15m)),
    ];

    private static ReferenceData TwoBooks() => new(Two(Synthetic.DeviceSource()), Devs, Two(Synthetic.OptionSource()), Opts, Synthetic.SoftwareSource(), []);

    private static CalculationResult R(ReferenceData b, params FleetLine[] l) => QuoteCalculator.Release1.Calculate(new QuoteInput(Assumptions(), l, [], []), b);

    private static string Tiers(CalculationResult r) => r.Priced
        ? string.Join(",", r.Lines.OrderBy(l => l.LineNumber).Select(l => $"L{l.LineNumber}:{l.AppliedTier}:{l.PoolQuantity}:{l.HardwareCostPerDevice}"))
        : "NOT PRICED " + string.Join(";", r.Issues.Where(i => i.Severity == IssueSeverity.Blocking).Select(i => $"{i.Code}@{i.Target}"));

    private static readonly PurchaseSection Sec = new("a", "a", SectionClass.Office, 0.25m, 0m);

    private static CalculationResult P(ReferenceData b, TierOverride t, params PurchaseLine[] lines) =>
        QuoteCalculator.Release1.CalculatePurchase(new PurchaseQuoteInput(Assumptions(), [Sec], lines, [], [], null, t), b, new PurchaseCatalogue(b, CatalogueOverlay.Empty));

    private static string PCost(CalculationResult r) => r.Priced
        ? string.Join(",", r.Purchase!.Lines.Select(l => $"L{l.LineNumber}:{l.UnitCost}:{l.Status}"))
        : "NOT PRICED " + string.Join(";", r.Issues.Where(i => i.Severity == IssueSeverity.Blocking).Select(i => $"{i.Code}@{i.Target}")) + $" lines={(r.Purchase?.Lines is null ? "null" : r.Purchase.Lines.Count.ToString())}";

    [Fact]
    public void G2632_head_three_tier_hash_and_tiers()
    {
        var input = new QuoteInput(Assumptions(), [new FleetLine(1, Synthetic.A4Mono, 12m, 1000m, 0m)], [], []);
        output.WriteLine($"GATE head hash {QuoteCalculator.Release1.Calculate(input, Synthetic.Books()).InputHash}");
        string[] pools = ["P9", "P10", "P20", "P40"];
        var devices = pools.Select((p, i) => new DeviceRecord($"G-{i}", $"g{i}", "G", PaperFormat.A4, PrintType.Mono, p, 1000m + i, 900m + i, 800m + i, 0m, 0m, "OK")).ToList();
        var books = new ReferenceData(Synthetic.DeviceSource(), devices, Synthetic.OptionSource(), [], Synthetic.SoftwareSource(), []);
        decimal[] qty = [9m, 10m, 20m, 40m];
        var r = QuoteCalculator.Release1.Calculate(new QuoteInput(Assumptions(), [.. qty.Select((q, i) => new FleetLine(i + 1, $"G-{i}", q, 0m, 0m))], [], []), books);
        output.WriteLine("GATE head tiers " + string.Join(",", r.Lines.OrderBy(l => l.LineNumber).Select(l => $"{l.AppliedTier}:{l.HardwareCostPerDevice}")));
        var pin = new PurchaseQuoteInput(Assumptions(), [Sec], [new PurchaseLine(1, "a", CatalogueKeys.Device(Synthetic.A4Mono), null, 12)], [], []);
        var pr = QuoteCalculator.Release1.CalculatePurchase(pin, Synthetic.Books(), new PurchaseCatalogue(Synthetic.Books(), CatalogueOverlay.Empty));
        output.WriteLine($"GATE head purchase hash {pr.InputHash} priced {pr.Priced} cost {pr.Purchase?.Lines[0].UnitCost}");
        output.WriteLine($"GATE head versions {QuoteCalculator.EngineVersion} {QuoteCalculator.PurchaseEngineVersion}");
    }

    [Fact]
    public void G2632_head_two_tier_probes()
    {
        var b = TwoBooks();
        output.WriteLine("GATE R39 " + Tiers(R(b, new FleetLine(1, "GX", 39m, 0m, 0m))));
        output.WriteLine("GATE R40 " + Tiers(R(b, new FleetLine(1, "GX", 40m, 0m, 0m))));
        output.WriteLine("GATE R20+19 " + Tiers(R(b, new FleetLine(1, "GX", 20m, 0m, 0m), new FleetLine(2, "GX", 19m, 0m, 0m))));
        output.WriteLine("GATE R20+20 " + Tiers(R(b, new FleetLine(1, "GX", 20m, 0m, 0m), new FleetLine(2, "GX", 20m, 0m, 0m))));
        output.WriteLine("GATE R30|30 " + Tiers(R(b, new FleetLine(1, "GX", 30m, 0m, 0m), new FleetLine(2, "GY", 30m, 0m, 0m))));
        output.WriteLine("GATE R39.5 " + Tiers(R(b, new FleetLine(1, "GX", 39.5m, 0m, 0m))));
        output.WriteLine("GATE Rstandalone45 " + Tiers(R(b, new FleetLine(1, "GS", 45m, 0m, 0m))));
        output.WriteLine("GATE RzeroPlus40 " + Tiers(R(b, new FleetLine(1, "GZ", 40m, 0m, 0m))));
        output.WriteLine("GATE Rovr-Growth-on-L2 " + Tiers(R(b, new FleetLine(1, "GX", 40m, 0m, 0m), new FleetLine(2, "GY", 5m, 0m, 0m, TierOverride.Growth))));
        output.WriteLine("GATE Rovr-Core " + Tiers(R(b, new FleetLine(1, "GX", 5m, 0m, 0m, TierOverride.Core))));
        output.WriteLine("GATE Rovr-Scale-at-40 " + Tiers(R(b, new FleetLine(1, "GX", 40m, 0m, 0m, TierOverride.Scale))));
        var opt = QuoteCalculator.Release1.Calculate(new QuoteInput(Assumptions(), [new FleetLine(1, "GX", 40m, 0m, 0m)], [new HardwareBomLine(1, "OPT-NOPLUS", 1), new HardwareBomLine(1, "OPT-PLUS", 1)], []), b);
        output.WriteLine($"GATE Ropt40 priced={opt.Priced} " + string.Join(",", opt.HardwareBom.Select(h => $"{h.OptionSku}:{h.AppliedTier}:{h.AppliedUnitPrice}:{h.ExtendedPerDevice}")) + " issues=" + string.Join(";", opt.Issues.Select(i => $"{i.Severity}:{i.Code}")));

        output.WriteLine("GATE P39 " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 39))));
        output.WriteLine("GATE P40 " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 40))));
        output.WriteLine("GATE P20+20 " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 20), new PurchaseLine(2, "a", CatalogueKeys.Device("GX"), null, 20))));
        output.WriteLine("GATE P30|30 " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 30), new PurchaseLine(2, "a", CatalogueKeys.Device("GY"), null, 30))));
        output.WriteLine("GATE P39+1optional " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 39), new PurchaseLine(2, "a", CatalogueKeys.Device("GX"), null, 1) { Optional = true })));
        output.WriteLine("GATE P40+optNoPlus " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 40), new PurchaseLine(2, "a", CatalogueKeys.Option("GX", "OPT-NOPLUS"), null, 1))));
        output.WriteLine("GATE Pstandalone45 " + PCost(P(b, TierOverride.Auto, new PurchaseLine(1, "a", CatalogueKeys.Device("GS"), null, 45))));
        output.WriteLine("GATE Povr-Core " + PCost(P(b, TierOverride.Core, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 40))));
        output.WriteLine("GATE Povr-Growth " + PCost(P(b, TierOverride.Growth, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 5))));
        output.WriteLine("GATE Povr-Scale " + PCost(P(b, TierOverride.Scale, new PurchaseLine(1, "a", CatalogueKeys.Device("GX"), null, 40))));

        var row = new PurchaseCatalogue(b, CatalogueOverlay.Empty).Items.Single(i => i.Sku == "GX");
        output.WriteLine($"GATE cat2 Core={row.CostFor(Tier.Core)} Growth={row.CostFor(Tier.Growth)} Scale={row.CostFor(Tier.Scale)} Plus={row.CostFor(Tier.ScalePlus)}");
        var row3 = new PurchaseCatalogue(Synthetic.Books(), CatalogueOverlay.Empty).Items.First(i => i.ItemClass == ItemClass.Device);
        output.WriteLine($"GATE cat3 Plus={row3.CostFor(Tier.ScalePlus)} Scale={row3.CostFor(Tier.Scale)}");
        try { _ = Synthetic.Devices[0].PriceFor(Tier.ScalePlus); output.WriteLine("GATE three-tier PriceFor(ScalePlus) returned"); }
        catch (Exception e) { output.WriteLine($"GATE three-tier PriceFor(ScalePlus) throws {e.GetType().Name}"); }
        try { _ = QuoteCalculator.TierForPool("x", 5m, (TierModel)7); } catch (Exception e) { output.WriteLine($"GATE unknown model throws {e.GetType().Name}"); }
        try { _ = Devs[0].PriceFor((Tier)9); } catch (Exception e) { output.WriteLine($"GATE unknown tier throws {e.GetType().Name}"); }
        // Three-tier device record with a stray Scale Plus price in a three-tier source: never read (40 is Scale).
        var stray = new ReferenceData(Synthetic.DeviceSource(), [Devs[0] with { CorePrice = 600m, GrowthPrice = 550m }], Synthetic.OptionSource(), [], Synthetic.SoftwareSource(), []);
        output.WriteLine("GATE three-tier stray Plus at 40 " + Tiers(R(stray, new FleetLine(1, "GX", 40m, 0m, 0m))));
    }
}
