using System.Buffers.Binary;
using System.Diagnostics.CodeAnalysis;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using MpsCalc.Api.Contracts;
using MpsCalc.Api.Infrastructure;
using MpsCalc.Api.Inventory;
using MpsCalc.Api.Sources;
using MpsCalc.Engine.Calculation;
using MpsCalc.Engine.Currency;
using MpsCalc.Engine.Results;

namespace MpsCalc.Api.Quotes;

/// <summary>
/// The quote lifecycle endpoints of <c>docs/api/openapi.json</c> (spec §22). Pricing happens here, on the server, against the
/// active source versions; a request carries no price. Every change to a quote happens under its lock; approved and
/// submitted snapshots are written once and never changed.
/// </summary>
public static class QuoteEndpoints
{
    /// <summary>
    /// Roles that may read quotes and snapshots (spec §4: Seller works drafts, Approver reads submitted snapshots; an
    /// Administrator runs the source lifecycle). Gate B04 F-12: a caller with no role read everything.
    /// </summary>
    private static readonly string[] QuoteReaders = [Roles.Seller, Roles.Approver];

    public const int MaxFleetLines = 500;
    public const int MaxBomLines = 2000;

    // Technical input bounds (gate B04 F-6): far beyond any real deal, and small enough that no product the engine forms
    // can leave System.Decimal's range. They are not business rules; a pricing limit is the Pricing Owner's to set.
    public const decimal MaxQuantity = 1_000_000m;
    public const decimal MaxPagesPerDeviceMonth = 10_000_000m;
    public const decimal MaxRate = 10m;
    public const decimal MaxMoney = 1_000_000m;
    public const int MaxQuantityPerDevice = 1_000;
    public const int MaxOpportunityDevices = 100_000; // B309 T-V0-1
    public const int MaxOpportunityNotes = 2_000;

    private static readonly TimeZoneInfo Sydney = TimeZoneInfo.FindSystemTimeZoneById("Australia/Sydney");

    public static void MapQuoteApi(this IEndpointRouteBuilder app)
    {
        app.MapPost("/api/v1/quotes", Create);
        app.MapGet("/api/v1/quotes/{quoteId}", Get);
        app.MapPatch("/api/v1/quotes/{quoteId}/draft", UpdateDraft);
        app.MapPost("/api/v1/quotes/{quoteId}/calculate", Calculate);
        app.MapPost("/api/v1/quotes/{quoteId}/submit", Submit);
        app.MapPost("/api/v1/quotes/{quoteId}/approve", Approve);
        app.MapPost("/api/v1/quotes/{quoteId}/reject", Reject);
        app.MapPost("/api/v1/quotes/{quoteId}/new-version", NewVersion);
        app.MapPost("/api/v1/quotes/{quoteId}/duplicate", Duplicate);
        app.MapPost("/api/v1/quotes/{quoteId}/outcome", RecordOutcome);
        app.MapPost("/api/v1/quotes/{quoteId}/outcome/correction", CorrectOutcome); // B444 (MPSCALC-172, C-23 MPS-7)
        app.MapGet("/api/v1/snapshots/{snapshotId}", GetSnapshot);
        app.MapGet("/api/v1/quotes", ListQuotes);
        app.MapGet("/api/v1/quotes/figures", Figures); // B46 item 2: a literal segment wins over {quoteId}
        app.MapGet("/api/v1/quotes/{quoteId}/proposal", GetProposal);
        app.MapGet("/api/v1/quotes/{quoteId}/versions/{versionNumber}/diff", VersionDiff); // B309 T-V0-5
        app.MapGet("/api/v1/catalogue/devices", ListDevices);
        app.MapGet("/api/v1/catalogue/devices/{sku}/options", ListDeviceOptions);
        app.MapGet("/api/v1/catalogue/software", ListSoftware);
    }

    // ------------------------------------------------------------------ handlers

    private static async Task<IResult> Create(HttpContext ctx, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        var (draft, error) = await Read<QuoteDraftDto>(ctx.Request);
        if (error is not null || (error = Validate(draft!)) is not null || (error = TaxRateFixed(draft!)) is not null || (error = InRange(draft!)) is not null || (error = InternalInputs(draft!, caller)) is not null)
        {
            return error;
        }
        // B17 I-2: purchase price inputs, sell overrides and manual items need Seller AND internal-metrics.
        var (allowed, refusal) = PricingPolicy.Apply(draft!, stored: null, caller);
        if (refusal is { } r)
        {
            return Problem(StatusCodes.Status403Forbidden, r.Code, r.Detail);
        }
        var now = clock.GetUtcNow();
        var stored = FleetLineIds.Assign(WithServerTax(allowed!)); // MPSCALC-170: every fleet line gets its own id
        // B17 ADDENDUM-2: the starting purchase prices and internal inputs are the audit's first entries. They are worked out before
        // the quote is stored, so a draft that cannot be audited leaves no quote behind.
        var start = PriceAudit.Diff(null, stored).Concat(PriceAudit.RentalOverrides(null, stored)).Concat(CreateAuditSeam?.Invoke(stored) ?? []).ToList(); // + B35 item 3
        // MPSCALC-233 (the product owner's 2026-11-30 ruling: create refuses a taken reference): a quoteRef that the current version of another
        // stored quote already holds is refused with the existing 400 BAD_REQUEST and its existing headline, no entry, and nothing is stored, as a
        // typed copy reference is. A blank or absent quoteRef is not looked at.
        var q = string.IsNullOrWhiteSpace(stored.QuoteRef) ? store.Add(stored, caller.User, caller.DisplayName, now) : store.AddIfRefFree(stored, caller.User, caller.DisplayName, now);
        if (q is null)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");
        }
        ctx.Response.Headers.Location = $"/api/v1/quotes/{q.QuoteId}";
        lock (q.Lock)
        {
            if (start.Count > 0)
            {
                q.Current.PriceAudit.AddRange(PriceAudit.Entries(start, 0, now, caller, PriceAudit.CreatedReason));
            }
            QuoteEvents.Record(q, QuoteEvents.Created, now, caller, q.Current.Number, q.Current.Revision); // B35 item 2
            store.Save(q);
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options, statusCode: StatusCodes.Status201Created);
        }
    }

    private static IResult Get(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    private static async Task<IResult> UpdateDraft(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        var (req, error) = await Read<UpdateDraftRequest>(ctx.Request);
        if (error is null && req!.Draft is null)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.", ["draft is required."]); // a null draft: every check below reads it
        }
        if (error is not null || (error = Validate(req!.Draft)) is not null || (error = TaxRateFixed(req.Draft)) is not null || (error = InternalInputs(req.Draft, caller)) is not null)
        {
            return error;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        // MPSCALC-233 (the product owner's 2026-11-30 ruling): an edit may look at every other quote's reference, so the store's reference lock is
        // taken first and the quote's own lock second (the one lock order of QuoteStore.RefLock).
        lock (store.RefLock)
        lock (q.Lock)
        {
            if (NotOwner(q, caller) is { } notOwner)
            {
                return notOwner;
            }
            var v = q.Current;
            if (NotEditable(v) is { } notEditable)
            {
                return notEditable;
            }
            // C-62: who and what state come before the value's range, so a refusal about the quote is not hidden behind a 400 about a number.
            // The range still comes before the stale-revision check.
            if (InRange(req.Draft) is { } outOfRange)
            {
                return outOfRange;
            }
            if (req.Revision != v.Revision)
            {
                return Stale(v);
            }
            // B17 I-2: purchase price inputs, sell overrides and manual items need Seller AND internal-metrics; what the caller
            // cannot see is kept from the stored draft.
            var (allowed, refusal) = PricingPolicy.Apply(req.Draft, v.Draft, caller);
            if (refusal is { } r)
            {
                return Problem(StatusCodes.Status403Forbidden, r.Code, r.Detail);
            }
            // The reason's bound is checked after authorisation, so a caller without the right gets 403, not 400 (gate B19 G-2).
            if (req.Reason?.Length > PriceAudit.MaxReason || HasControlCharacter(req.Reason, allowLineBreaks: true))
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", $"A reason is at most {PriceAudit.MaxReason} characters, with no control character (line breaks and tabs are allowed).");
            }
            // A caller without internal-metrics never sees the target GP, so their draft cannot carry it: keep the stored one.
            // MPSCALC-170: the fleet line ids are kept or assigned before the unchanged-draft check and the audit, so a draft sent back
            // without ids is still the same draft, and the audit follows a renumbered line by its id.
            var next = FleetLineIds.Keep(WithServerTax(caller.SeesInternalMetrics
                ? allowed!
                : allowed! with { Assumptions = allowed.Assumptions with { TargetGrossMargin = v.Draft.Assumptions.TargetGrossMargin } }), v.Draft);
            // B309 T-V0-3 (MPSCALC-209): saving the draft back unchanged is not a change. Nothing is stored, audited or recorded, and the
            // revision, updatedAt and latest calculation stay as they were (the stale check above still came first).
            if (PriceAudit.SameDraft(v.Draft, next))
            {
                return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
            }
            // B17 ADDENDUM-2 (MPSCALC-33): a change to an audited purchase field needs a reason, and is recorded.
            var changes = PriceAudit.Diff(v.Draft, next);
            if (changes.Count > 0 && string.IsNullOrWhiteSpace(req.Reason))
            {
                return Problem(StatusCodes.Status400BadRequest, "PRICE_REASON_REQUIRED",
                    "This change sets or changes purchase prices or internal inputs; send a reason (1 to 500 characters).");
            }
            // MPSCALC-233 (the product owner's 2026-11-30 ruling: an edit refuses a taken reference): an edit that changes quoteRef to one the current
            // version of another stored quote already holds is refused with the existing 400 BAD_REQUEST and its existing headline, no entry, and
            // nothing is stored. A blank quoteRef, and one the edit leaves as it was, are not looked at, so a quote stored before this rule still saves.
            if (!string.IsNullOrWhiteSpace(next.QuoteRef) && !string.Equals(next.QuoteRef, v.Draft.QuoteRef, StringComparison.Ordinal) && store.RefHeldByOther(next.QuoteRef, q))
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");
            }
            var now = clock.GetUtcNow();
            if (changes.Count > 0)
            {
                v.PriceAudit.AddRange(PriceAudit.Entries(changes, v.PriceAudit.Count, now, caller, req.Reason!.Trim()));
            }
            // B35 item 3: rental fleet overrides are recorded with the save's reason, or none (not required this round).
            var rental = PriceAudit.RentalOverrides(v.Draft, next);
            if (rental.Count > 0)
            {
                v.PriceAudit.AddRange(PriceAudit.Entries(rental, v.PriceAudit.Count, now, caller, string.IsNullOrWhiteSpace(req.Reason) ? null : req.Reason.Trim()));
            }
            // B309 T-V0-6 (MPSCALC-236): customer, reference, term and the opportunity fields are recorded with old and new, and need no
            // reason (it is kept when sent). A save that changes none of them records nothing here.
            var profile = PriceAudit.ProfileEdits(v.Draft, next);
            if (profile.Count > 0)
            {
                v.PriceAudit.AddRange(PriceAudit.Entries(profile, v.PriceAudit.Count, now, caller, string.IsNullOrWhiteSpace(req.Reason) ? null : req.Reason.Trim()));
            }
            v.Draft = next;
            v.Revision++;
            v.UpdatedAt = now;
            QuoteEvents.Record(q, QuoteEvents.DraftUpdated, now, caller, v.Number, v.Revision, reason: req.Reason); // B35 item 2
            store.Save(q);
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    private static async Task<IResult> Calculate(HttpContext ctx, string quoteId, QuoteStore store, IActiveSources sources, PricingDefaults defaults, CatalogueOverlayStore overlay, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        var (req, error) = await Read<CalculateRequest>(ctx.Request);
        if (error is not null)
        {
            return error;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            if (NotOwner(q, caller) is { } notOwner)
            {
                return notOwner;
            }
            var v = q.Current;
            if (NotCalculable(v) is { } notCalculable)
            {
                return notCalculable;
            }
            if (req!.Revision != v.Revision)
            {
                return Stale(v);
            }
            if (IsEmpty(v.Draft))
            {
                return EmptyQuote(StatusCodes.Status409Conflict, "INVALID_STATE");
            }
            if (sources.Current is not { } active)
            {
                return Problem(StatusCodes.Status503ServiceUnavailable, "SOURCES_UNAVAILABLE", SourcesUnavailableWords);
            }
            var now = clock.GetUtcNow();
            var date = DateOnly.FromDateTime(TimeZoneInfo.ConvertTime(now, Sydney).DateTime);
            decimal targetGp = v.Draft.Assumptions.TargetGrossMargin ?? defaults.TargetGrossMargin;
            CalculationResult result;
            try
            {
                result = v.Draft.IsPurchase()
                    // B17: the purchase engine, against the books with the catalogue overlay over them.
                    ? QuoteCalculator.Release1.CalculatePurchase(PurchaseMapping.ToEngineInput(v.Draft, date, targetGp, defaults.PurchaseMarkup),
                        active.Reference, new MpsCalc.Engine.Reference.PurchaseCatalogue(active.Reference, overlay.Snapshot(), active.Catalogue.Supplies))
                    : QuoteCalculator.Release1.Calculate(Mapping.ToEngineInput(v.Draft, date, targetGp), active.Reference);
            }
            catch (ArithmeticException)
            {
                // Overflow (or division by zero) inside the bounds, e.g. target GP within 1e-28 of 1. The draft cannot be priced
                // in decimal; the previous calculation stays as it was (gate B04 F-6). The message names no value.
                return Problem(StatusCodes.Status400BadRequest, "INPUT_OUT_OF_RANGE",
                    "The draft's inputs take the calculation beyond the range of exact decimal arithmetic (for example a target GP too close to 100%). Change them and recalculate.");
            }
            // A deal-usage quote counts its non-optional, non-credit device lines (X-25); with none it is blocked like the empty quote. This
            // is judged on the engine's resolved lines (the item class comes from the catalogue, the overlay or the quote's manual items),
            // and a Blocking issue is reported first.
            if (result is { Priced: true, Purchase: { } purchase } && !result.HasBlockingIssues && NoCountedDevice(v.Draft, purchase))
            {
                return EmptyQuote(StatusCodes.Status409Conflict, "INVALID_STATE");
            }
            var models = new Dictionary<string, string>(StringComparer.Ordinal);
            foreach (var f in v.Draft.Fleet ?? [])
            {
                if (f.DeviceSku is { } sku && active.Reference.TryGetDevice(sku, out var device))
                {
                    models[sku] = device.Model;
                }
            }
            var record = new CalculationRecord(QuoteStore.NewId("calc"), targetGp, result, q.QuoteId, v.VersionId, v.Revision, now, date,
                Mapping.WhatChanged(v.Latest?.Result, result), models);
            v.Latest = record;
            QuoteEvents.Record(q, QuoteEvents.Calculated, now, caller, v.Number, v.Revision, calculationId: record.CalculationId); // B35 item 2
            store.Save(q);
            return Results.Json(Mapping.ToDto(record, caller.SeesInternalMetrics), ApiJson.Options);
        }
    }

    private static async Task<IResult> Submit(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        var (req, error) = await Read<SubmitRequest>(ctx.Request);
        if (error is not null)
        {
            return error;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            if (NotOwner(q, caller) is { } notOwner)
            {
                return notOwner;
            }
            var v = q.Current;
            if (NotSubmittable(v) is { } notSubmittable)
            {
                return notSubmittable;
            }
            if (req!.Revision != v.Revision)
            {
                return Stale(v);
            }
            if (NoSubmittableCalculation(v, req.CalculationId) is { } noCalculation)
            {
                return noCalculation;
            }
            var calc = v.Latest!;
            var now = clock.GetUtcNow();
            string id = QuoteStore.NewId("snap");
            var content = new SnapshotDto
            {
                SnapshotId = id,
                Kind = "Submitted",
                QuoteId = q.QuoteId,
                VersionId = v.VersionId,
                VersionNumber = v.Number,
                Revision = v.Revision,
                CreatedAt = now,
                CreatedBy = caller.User,
                Draft = v.Draft,
                Calculation = Mapping.ToDto(calc, internalMetrics: true),
                PriceAudit = v.PriceAudit.Count == 0 ? null : [.. v.PriceAudit], // frozen with the snapshot (ADDENDUM-2)
            };
            snapshots.Add(id, JsonSerializer.SerializeToUtf8Bytes(content, ApiJson.Options));
            v.Status = VersionStatus.Submitted;
            v.SubmittedSnapshotId = id;
            v.SubmittedBy = caller.User;
            v.UpdatedAt = now;
            QuoteEvents.Record(q, QuoteEvents.Submitted, now, caller, v.Number, v.Revision, calculationId: calc.CalculationId, snapshotId: id); // B35 item 2
            store.Save(q);
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    private static async Task<IResult> Approve(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Approver))
        {
            return denied;
        }
        ApproveRequest? req = null;
        if (ctx.Request.ContentLength is > 0 || ctx.Request.Headers.TransferEncoding.Count > 0)
        {
            (req, var error) = await Read<ApproveRequest>(ctx.Request);
            if (error is not null)
            {
                return error;
            }
            if (req!.Comment?.Length > 2000 || HasControlCharacter(req.Comment, allowLineBreaks: true))
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "A comment is at most 2000 characters, with no control character (line breaks and tabs are allowed).");
            }
            // MPSCALC-274: a blank reference is no reference; a present one is at most 100 code units with no control character.
            if (!string.IsNullOrWhiteSpace(req.AuthorisationReference)
                && (req.AuthorisationReference.Length > MaxReferenceLength || HasControlCharacter(req.AuthorisationReference, allowLineBreaks: false)))
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", AuthorisationReferenceWords);
            }
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            var v = q.Current;
            if (NotSubmitted(v, "approved") is { } notSubmitted)
            {
                return notSubmitted;
            }
            var submitted = JsonSerializer.Deserialize<SnapshotDto>(snapshots.Find(v.SubmittedSnapshotId!)!.Content, ApiJson.Options)!; // NotSubmitted checked it
            // B309 T-V0-4 (MPSCALC-234): the submitted calculation is read again; one that still holds a Blocking issue is not approved.
            if (SubmittedBlocked(submitted.Calculation) is { } blocked)
            {
                return blocked;
            }
            var now = clock.GetUtcNow();
            string id = QuoteStore.NewId("snap");
            var approved = submitted with { SnapshotId = id, Kind = "Approved", CreatedAt = now, CreatedBy = caller.User, Comment = req?.Comment };
            snapshots.Add(id, JsonSerializer.SerializeToUtf8Bytes(approved, ApiJson.Options));
            foreach (var older in q.Versions.Where(x => x != v && x.Status == VersionStatus.Approved))
            {
                older.Status = VersionStatus.Superseded; // FR-REV-013: retained, marked non-current
            }
            v.Status = VersionStatus.Approved;
            v.ApprovedSnapshotId = id;
            v.UpdatedAt = now;
            // B35 item 2: the approver's comment, if any, is the event's reason. B444 (MPSCALC-137, K-01): marked when it is a self-approval.
            // MPSCALC-274: the typed authorisation reference is written beside it; the approver recorded (by, the snapshot's createdBy) is
            // always the signed-in caller, whatever is typed.
            QuoteEvents.Record(q, QuoteEvents.Approved, now, caller, v.Number, v.Revision, reason: req?.Comment,
                calculationId: submitted.Calculation.CalculationId, snapshotId: id, selfApproval: SelfApprovalMarker(q, v, submitted.CreatedBy, caller),
                authorisationReference: req?.AuthorisationReference);
            store.Save(q);
            return Results.Json(new ApprovalDto(q.QuoteId, v.VersionId, "Approved", id, now, caller.User), ApiJson.Options);
        }
    }

    private static async Task<IResult> Reject(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Approver))
        {
            return denied;
        }
        var (req, error) = await Read<RejectRequest>(ctx.Request);
        if (error is not null)
        {
            return error;
        }
        if (string.IsNullOrWhiteSpace(req!.Reason) || req.Reason.Length > 2000)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "A rejection needs a reason of 1 to 2000 characters (FR-REV-011).");
        }
        if (HasControlCharacter(req.Reason, allowLineBreaks: true))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The reason contains a control character (line breaks and tabs are allowed).");
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            var v = q.Current;
            if (NotSubmitted(v, "rejected") is { } notSubmitted)
            {
                return notSubmitted;
            }
            bool? self = SelfApprovalMarker(q, v, SubmittedBy(snapshots, v), caller); // B444 (MPSCALC-137): read before the status changes
            v.Status = VersionStatus.Draft;
            v.RejectionReason = req.Reason.Trim();
            v.Revision++; // editing resumes from a new revision; the submitted snapshot stays as it was
            v.UpdatedAt = clock.GetUtcNow();
            QuoteEvents.Record(q, QuoteEvents.Rejected, v.UpdatedAt, caller, v.Number, v.Revision, reason: v.RejectionReason,
                snapshotId: v.SubmittedSnapshotId, selfApproval: self); // B35 item 2; B444: marked when it is a self-approval
            store.Save(q);
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    private static IResult NewVersion(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            var v = q.Current;
            if (v.Status != VersionStatus.Approved)
            {
                return Problem(StatusCodes.Status409Conflict, "INVALID_STATE", $"Version {v.Number} is {v.Status}; a new version starts from an Approved version (FR-REV-012).");
            }
            q.Versions.Add(new VersionState
            {
                VersionId = QuoteStore.NewId("qv"),
                Number = v.Number + 1,
                ParentApprovedVersionId = v.VersionId,
                Status = VersionStatus.Draft,
                Draft = v.Draft,
                UpdatedAt = clock.GetUtcNow(),
            });
            QuoteEvents.Record(q, QuoteEvents.NewVersion, q.Current.UpdatedAt, caller, q.Current.Number, q.Current.Revision); // B35 item 2
            store.Save(q);
            ctx.Response.Headers.Location = $"/api/v1/quotes/{q.QuoteId}";
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options, statusCode: StatusCodes.Status201Created);
        }
    }

    /// <summary>
    /// MPSCALC-46 (FR-REV-012, FR-DB-008): a new quote (new id, version 1, Draft, revision 1) owned by the caller, from the
    /// source quote's current version's draft. Nothing else is copied: no status, approval or rejection, approver, snapshot,
    /// calculation or price audit. The copied draft passes Create's checks against the caller (I-2), except the tax rate,
    /// which the server sets (C-12). The source is not changed. B309 T-V0-2 (MPSCALC-233): the copy has its own quoteRef, the
    /// one in the optional body or the source's with <c>-COPY</c> added (<c>-COPY-2</c>, <c>-COPY-3</c> and on while that is held, the product
    /// owner's 2026-11-30 ruling); the <c>duplicated-from</c> event names the source.
    /// The copy's hidden pricing inputs (section markup and rebate, line pricing method, supplies) are not refused by those checks:
    /// they are copied unchanged, as an edit keeps them (PricingPolicy copy mode; the product owner's 2026-11-12 ruling).
    /// </summary>
    private static async Task<IResult> Duplicate(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller))
        {
            return denied;
        }
        // B309 T-V0-2: the body is optional (every earlier caller sends none); when present it may carry the copy's own reference.
        DuplicateRequest? req = null;
        if (ctx.Request.ContentLength is > 0 || ctx.Request.Headers.TransferEncoding.Count > 0)
        {
            (req, var bodyError) = await Read<DuplicateRequest>(ctx.Request);
            if (bodyError is not null)
            {
                return bodyError;
            }
        }
        // The caller must be able to read the source, as Get: a quote role and a loaded quote.
        if (!QuoteReaders.Any(caller.Is))
        {
            return Problem(StatusCodes.Status403Forbidden, "FORBIDDEN", $"Reading a quote needs the role {string.Join(" or ", QuoteReaders)} (SEC-RBAC-001).");
        }
        var source = store.Find(quoteId);
        if (source is null)
        {
            return NotFound(quoteId);
        }
        QuoteDraftDto copied;
        QuoteDraftDto sourceDraft;
        lock (source.Lock)
        {
            sourceDraft = source.Current.Draft;
            copied = WithServerTax(sourceDraft);
        }
        // B309 T-V0-2 (MPSCALC-233): the copy has its own reference: the one given, else the source's with -COPY added.
        copied = copied with { QuoteRef = string.IsNullOrWhiteSpace(req?.QuoteRef) ? CopyRef(copied.QuoteRef) : req.QuoteRef };
        var typedRef = !string.IsNullOrWhiteSpace(req?.QuoteRef);
        if ((Validate(copied) ?? InRange(copied) ?? InternalInputs(copied, caller)) is { } error)
        {
            return error;
        }
        // The product owner's 2026-11-12 ruling: the copy keeps the source's hidden inputs unchanged (as an edit keeps them), and gets
        // no rebate default; manual items and visible prices are still refused for a caller without pricing rights.
        var (allowed, refusal) = PricingPolicy.Apply(copied, stored: null, caller, copy: true);
        if (refusal is { } r)
        {
            return Problem(StatusCodes.Status403Forbidden, r.Code, r.Detail);
        }
        allowed = FleetLineIds.Keep(allowed!, sourceDraft); // MPSCALC-170: the copy keeps the source's fleet line ids (scoped to one quote)
        var now = clock.GetUtcNow();
        // The copy's audit starts with its own entries, as Create's, worked out before the copy is stored; the source's audit stays
        // with the source.
        var start = PriceAudit.Diff(null, allowed!).Concat(PriceAudit.RentalOverrides(null, allowed!)).ToList();
        // MPSCALC-233 (the product owner's 2026-11-11 ruling: refuse): a reference the caller TYPED that another quote already holds is refused with the
        // existing 400 BAD_REQUEST and nothing is stored; the answer carries the existing headline and no entry, because the sentence the caller reads is
        // the product owner's words card, not this change. A reference the server derived (no body, {} or a blank quoteRef) is not refused.
        // MPSCALC-233 (the product owner's 2026-11-30 ruling: an automatic copy name takes the next free number): a derived reference is the source's
        // with -COPY, else -COPY-2, -COPY-3 and on, the first that the current version of no stored quote holds, looked at and stored under one lock;
        // so a derived reference is never refused and never shared. A source with no reference gives a copy with none.
        var q = typedRef ? store.AddIfRefFree(allowed!, caller.User, caller.DisplayName, now)
            : copied.QuoteRef is null ? store.Add(allowed!, caller.User, caller.DisplayName, now)
            : store.AddWithFreeRef(allowed!, n => CopyRef(sourceDraft.QuoteRef, n)!, caller.User, caller.DisplayName, now);
        if (q is null)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");
        }
        ctx.Response.Headers.Location = $"/api/v1/quotes/{q.QuoteId}";
        lock (q.Lock)
        {
            if (start.Count > 0)
            {
                q.Current.PriceAudit.AddRange(PriceAudit.Entries(start, 0, now, caller, PriceAudit.DuplicatedReason));
            }
            // B35 item 2: the copy is created from the source; the source records the copy (one lock at a time).
            QuoteEvents.Record(q, QuoteEvents.Created, now, caller, q.Current.Number, q.Current.Revision);
            QuoteEvents.Record(q, QuoteEvents.DuplicatedFrom, now, caller, q.Current.Number, q.Current.Revision, relatedQuoteId: source.QuoteId);
            store.Save(q);
        }
        lock (source.Lock)
        {
            QuoteEvents.Record(source, QuoteEvents.DuplicatedTo, now, caller, source.Current.Number, source.Current.Revision, relatedQuoteId: q.QuoteId);
            store.Save(source);
        }
        lock (q.Lock)
        {
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options, statusCode: StatusCodes.Status201Created);
        }
    }

    /// <summary>The reference a copy gets when none is given: the source's and <see cref="CopySuffix"/>; the source part is cut so the whole fits the 100-character bound, one unit short when the cut would split a surrogate pair. No source reference: none.</summary>
    internal static string? CopyRef(string? sourceRef) => CopyRef(sourceRef, 1);

    /// <summary>
    /// MPSCALC-233 (the product owner's 2026-11-30 ruling: an automatic copy name takes the next free number): the <paramref name="n"/>-th
    /// candidate for a derived reference. 1 ends <see cref="CopySuffix"/>; 2 and above end <c>-COPY-</c> and the number (-COPY-2, -COPY-3).
    /// The source part is cut as for 1, so every candidate is at most 100 UTF-16 code units and never holds half a surrogate pair.
    /// </summary>
    internal static string? CopyRef(string? sourceRef, int n)
    {
        if (string.IsNullOrWhiteSpace(sourceRef))
        {
            return null;
        }
        const int max = 100;
        string suffix = n <= 1 ? CopySuffix : CopySuffix + "-" + n.ToString(System.Globalization.CultureInfo.InvariantCulture);
        if (sourceRef.Length + suffix.Length <= max)
        {
            return sourceRef + suffix;
        }
        int cut = max - suffix.Length;
        if (char.IsHighSurrogate(sourceRef[cut - 1]) && char.IsLowSurrogate(sourceRef[cut]))
        {
            cut--; // never half a character: the pair is dropped whole
        }
        return sourceRef[..cut] + suffix;
    }

    public const string CopySuffix = "-COPY";

    /// <summary>
    /// B46 item 3 (D-5): record the quote's Won or Lost outcome, once, on an Approved current version: its owner (identity) or an
    /// Approver. It writes the quote's own outcome and one outcome-recorded event, and saves the quote; it never writes a
    /// snapshot, a version, a revision or updatedAt. A refused call records nothing, and so does one whose save fails (B37 K-1:
    /// the event is taken back, and the outcome with it).
    /// </summary>
    private static async Task<IResult> RecordOutcome(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        var (req, error) = await Read<RecordOutcomeRequest>(ctx.Request);
        if (error is not null)
        {
            return error;
        }
        if (req!.Outcome is not (QuoteOutcome.Won or QuoteOutcome.Lost))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "outcome must be won or lost.");
        }
        // MPSCALC-237: the acceptance reference and date go with won only, both or neither.
        bool hasReference = req.AcceptanceReference is not null, hasDate = req.AcceptanceDate is not null;
        if ((hasReference || hasDate) && req.Outcome != QuoteOutcome.Won)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", AcceptanceWithWonOnlyWords);
        }
        if (hasReference != hasDate)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", AcceptancePairWords);
        }
        if (hasReference && (string.IsNullOrWhiteSpace(req.AcceptanceReference) || req.AcceptanceReference.Length > MaxReferenceLength
            || HasControlCharacter(req.AcceptanceReference, allowLineBreaks: false)))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", AcceptanceReferenceWords);
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            if ((NotOutcomeRecorder(q, caller) ?? NotOutcomeRecordable(q)) is { } refused)
            {
                return refused;
            }
            var v = q.Current;
            var now = clock.GetUtcNow();
            using var unsaved = QuoteEvents.UnlessSaved(q);
            string? reference = hasReference ? req.AcceptanceReference!.Trim() : null;
            q.Outcome = new QuoteOutcome(req.Outcome, now, caller.User, caller.DisplayName, v.ApprovedSnapshotId!, v.Number, reference, req.AcceptanceDate);
            QuoteEvents.Record(q, QuoteEvents.OutcomeRecorded, now, caller, v.Number, v.Revision, reason: req.Outcome, snapshotId: v.ApprovedSnapshotId);
            if (reference is not null)
            {
                // MPSCALC-237 / MPSCALC-236: one accepted event after outcome-recorded, at the same time and on the same approved snapshot.
                QuoteEvents.Record(q, QuoteEvents.Accepted, now, caller, v.Number, v.Revision, snapshotId: v.ApprovedSnapshotId,
                    acceptanceReference: reference, acceptanceDate: req.AcceptanceDate);
            }
            try
            {
                store.Save(q);
            }
            catch
            {
                q.Outcome = null; // not saved: not recorded (the scope takes the event back)
                throw;
            }
            unsaved.Saved();
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    /// <summary>
    /// B444 (MPSCALC-172): the product owner's ruling C-23 MPS-7 = (a), "Approver only, with a reason and an audit record", and the
    /// coordinator's note beside it (an Approver may change or clear it). Corrects the quote's recorded outcome to won, lost or
    /// cleared, with a reason of 1 to 2000 characters. The outcome keeps the time, recorder and approved snapshot it was recorded
    /// with (only its value changes; cleared removes it); one outcome-corrected event holds the old value, the new value and the
    /// reason; the original outcome-recorded event is never rewritten. As <see cref="RecordOutcome"/>: no snapshot, version,
    /// revision or updatedAt is written, and a refused call or a failed save records nothing (B37 K-1).
    /// </summary>
    private static async Task<IResult> CorrectOutcome(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Approver))
        {
            return denied;
        }
        var (req, error) = await Read<OutcomeCorrectionRequest>(ctx.Request);
        if (error is not null)
        {
            return error;
        }
        if (req!.Outcome is not (QuoteOutcome.Won or QuoteOutcome.Lost or OutcomeCleared))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", CorrectionOutcomeWords);
        }
        // ADDENDUM-5 (gate B451-2): a reason a reader cannot see (only zero-width or format characters) or one carrying a bidi
        // control is no reason; same code and words as a blank one.
        if (CatalogueOverlayStore.IsMissingAuthor(req.Reason) || req.Reason!.Length > 2000 || HasBidiControl(req.Reason))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", CorrectionReasonWords);
        }
        if (HasControlCharacter(req.Reason, allowLineBreaks: true))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The reason contains a control character (line breaks and tabs are allowed).");
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            if (NotOutcomeCorrectable(q, req.Outcome) is { } refused)
            {
                return refused;
            }
            var previous = q.Outcome!;
            var v = q.Current;
            using var unsaved = QuoteEvents.UnlessSaved(q);
            // MPSCALC-237: a correction drops the acceptance record from the quote; the accepted event keeps what was recorded.
            q.Outcome = req.Outcome == OutcomeCleared ? null : previous with { Kind = req.Outcome, AcceptanceReference = null, AcceptanceDate = null };
            QuoteEvents.Record(q, QuoteEvents.OutcomeCorrected, clock.GetUtcNow(), caller, v.Number, v.Revision, reason: req.Reason,
                snapshotId: previous.SnapshotId, previousOutcome: previous.Kind, correctedOutcome: req.Outcome);
            try
            {
                store.Save(q);
            }
            catch
            {
                q.Outcome = previous; // not saved: not corrected (the scope takes the event back)
                throw;
            }
            unsaved.Saved();
            return Results.Json(ToDto(q, caller, snapshots, ctx.RequestServices), ApiJson.Options);
        }
    }

    /// <summary>B444 (MPSCALC-172): the correction value that removes the recorded outcome (the quote is open again).</summary>
    public const string OutcomeCleared = "cleared";

    /// <summary>ADDENDUM-5 (gate B451-2): a bidi embedding or override (U+202A to U+202E) or isolate (U+2066 to U+2069).</summary>
    private static bool HasBidiControl(string value) => value.Any(c => c is (>= '\u202A' and <= '\u202E') or (>= '\u2066' and <= '\u2069'));

    private static IResult GetSnapshot(HttpContext ctx, string snapshotId, SnapshotStore snapshots)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        var stored = snapshots.Find(snapshotId);
        if (stored is null)
        {
            return Problem(StatusCodes.Status404NotFound, "NOT_FOUND", $"No snapshot {snapshotId}.");
        }
        var snap = JsonSerializer.Deserialize<SnapshotDto>(stored.Content, ApiJson.Options)!;
        // The checksum is over the full stored content (internal metrics and target GP included), so a restricted caller
        // could test guesses of a hidden value against it (gate B04 F-1): only internal-metrics callers receive it.
        snap = caller.SeesInternalMetrics
            ? snap with { Checksum = stored.Checksum }
            : snap with { Checksum = null, Draft = Mapping.RedactDraft(snap.Draft), Calculation = Mapping.Restrict(snap.Calculation), PriceAudit = null };
        return Results.Json(snap, ApiJson.Options);
    }

    // B40 item 5: GET /api/v1/admin/sources moved to Sources/SourceAdminEndpoints.cs (ListSources), unchanged with the version store off.

    // ------------------------------------------------------------------ B09: quote list, proposal, catalogue reads

    private static IResult ListQuotes(HttpContext ctx, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        // B46 item 1: optional, AND-ed filters; anything else is refused rather than ignored.
        var (filter, bad) = QuoteFigures.ListFilter.Parse(ctx.Request.Query);
        if (bad is not null)
        {
            return Problem(StatusCodes.Status400BadRequest, "INVALID_FILTER", bad);
        }
        var now = clock.GetUtcNow();
        var rows = new List<QuoteSummaryDto>();
        foreach (var q in store.All())
        {
            lock (q.Lock)
            {
                var facts = QuoteFigures.Of(q, caller, snapshots, CallerCan(q, caller, snapshots), now);
                if (filter!.Matches(facts, now))
                {
                    // B309 T-V0-8: the staff-only columns go to internal-metrics callers only, whatever ToSummary fills.
                    var row = facts.ToSummary();
                    rows.Add(caller.SeesInternalMetrics ? row : Mapping.Restrict(row));
                }
            }
        }
        var ordered = rows.OrderByDescending(r => r.UpdatedAt).ThenBy(r => r.QuoteId, StringComparer.Ordinal).ToList();
        return Results.Json(new QuoteListDto(ordered), ApiJson.Options);
    }

    /// <summary>
    /// B46 item 2 (D-6): the Home screen's figures, aggregates only. Seller, Approver or Administrator (an Administrator cannot
    /// read the list, so this read carries figures and never a row). <c>scope=mine</c> needs Seller (400 SCOPE_MINE_NEEDS_SELLER);
    /// any other parameter or value is 400 INVALID_FILTER. No scope = all.
    /// </summary>
    private static IResult Figures(HttpContext ctx, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, Roles.Seller, Roles.Approver, Roles.Administrator))
        {
            return denied;
        }
        string scope = "all";
        foreach (var (name, value) in ctx.Request.Query)
        {
            if (name != "scope" || value.Count != 1 || value[0] is not ("mine" or "all"))
            {
                return Problem(StatusCodes.Status400BadRequest, "INVALID_FILTER", "The figures take one optional query parameter, scope=mine or scope=all.");
            }
            scope = value[0]!;
        }
        if (scope == "mine" && !caller.Is(Roles.Seller))
        {
            return Problem(StatusCodes.Status400BadRequest, "SCOPE_MINE_NEEDS_SELLER", "scope=mine counts your own quotes, which needs the role Seller. Leave scope out, or send scope=all.");
        }
        var now = clock.GetUtcNow();
        var facts = new List<QuoteFigures.Facts>();
        foreach (var q in store.All())
        {
            lock (q.Lock)
            {
                // Every quote: the Seller figures narrow to scope inside Figures; awaitingMyApproval never does (B49 Row 1).
                facts.Add(QuoteFigures.Of(q, caller, snapshots, CallerCan(q, caller, snapshots), now));
            }
        }
        return Results.Json(QuoteFigures.Figures(facts, caller, scope, now), ApiJson.Options);
    }

    /// <summary>
    /// The customer-safe proposal (MPSCALC-47/48). Approved → from the approved snapshot (immutable, independent of the active
    /// sources). Submitted → from the submitted snapshot, marked draft. Draft → from the latest calculation, marked draft, only
    /// while it matches the revision. B35 item 5 (MPSCALC-49): every successful generation records a proposal-generated event
    /// (time, version, user, draft or approved); a refused call records nothing, and so does one whose save fails (B37 K-1). It
    /// writes the quote file but changes neither the revision nor updatedAt, so an open draft never goes STALE_REVISION because
    /// someone generated its proposal.
    /// </summary>
    private static IResult GetProposal(HttpContext ctx, string quoteId, QuoteStore store, SnapshotStore snapshots, TimeProvider clock)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            var v = q.Current;
            IResult Generated(ProposalDto proposal, int revision, string? calculationId, string? snapshotId)
            {
                using var unsaved = QuoteEvents.UnlessSaved(q); // B37 K-1: a generation whose save throws records nothing
                QuoteEvents.Record(q, QuoteEvents.ProposalGenerated, clock.GetUtcNow(), caller, proposal.VersionNumber, revision,
                    calculationId: calculationId, snapshotId: snapshotId, isDraft: proposal.IsDraft);
                store.Save(q);
                unsaved.Saved();
                return Results.Json(proposal, ApiJson.Options);
            }
            if (v.Status == VersionStatus.Approved && v.ApprovedSnapshotId is { } snapId)
            {
                var snap = JsonSerializer.Deserialize<SnapshotDto>(snapshots.Find(snapId)!.Content, ApiJson.Options)!;
                if (IsEmpty(snap.Draft) || (snap.Calculation.Purchase is { } approvedPurchase && NoCountedDevice(snap.Draft, approvedPurchase)))
                {
                    return EmptyQuote(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE");
                }
                return Generated(Proposal.Project(q.QuoteId, snap.VersionNumber, isDraft: false, snap.CreatedAt, snap.Draft, snap.Calculation),
                    snap.Revision, snap.Calculation.CalculationId, snapId);
            }
            if (v.Status == VersionStatus.Submitted && v.SubmittedSnapshotId is { } submittedId)
            {
                // Submitted is not approved: still a draft proposal, read from the submitted snapshot (what the approver sees).
                var snap = JsonSerializer.Deserialize<SnapshotDto>(snapshots.Find(submittedId)!.Content, ApiJson.Options)!;
                if (IsEmpty(snap.Draft) || (snap.Calculation.Purchase is { } submittedPurchase && NoCountedDevice(snap.Draft, submittedPurchase)))
                {
                    return EmptyQuote(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE");
                }
                return Generated(Proposal.Project(q.QuoteId, snap.VersionNumber, isDraft: true, snap.Calculation.CalculatedAt, snap.Draft, snap.Calculation),
                    snap.Revision, snap.Calculation.CalculationId, submittedId);
            }
            if (IsEmpty(v.Draft))
            {
                return EmptyQuote(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE");
            }
            if (v.Latest is not { } calc || calc.Revision != v.Revision)
            {
                return Problem(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE", $"Version {v.Number} has no calculation for its current revision. Calculate it first.");
            }
            if (!calc.Result.Priced)
            {
                return Problem(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE", $"Version {v.Number}'s calculation is Blocked; resolve its blocking issues and recalculate.");
            }
            if (calc.Result.HasBlockingIssues)
            {
                // Same rule as submit (BLOCKING_ISSUES): a line-level Blocking issue would otherwise drop that line silently (gate B11 G-2).
                int n = calc.Result.Issues.Count(i => i.Severity == IssueSeverity.Blocking);
                return Problem(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE", $"Version {v.Number}'s calculation has {n} blocking issue(s); resolve them and recalculate.");
            }
            if (calc.Result.Purchase is { } calculatedPurchase && NoCountedDevice(v.Draft, calculatedPurchase))
            {
                return EmptyQuote(StatusCodes.Status409Conflict, "PROPOSAL_NOT_AVAILABLE");
            }
            return Generated(Proposal.Project(q.QuoteId, v.Number, isDraft: true, calc.CalculatedAt, v.Draft, Mapping.ToDto(calc, internalMetrics: false)),
                v.Revision, calc.CalculationId, snapshotId: null);
        }
    }

    /// <summary>
    /// B309 T-V0-5 (MPSCALC-235; V-81): what changed in version {versionNumber} compared with the version named by <c>against</c>:
    /// the draft fields that differ and the headline calculation figures that moved. A read of two stored versions: it writes
    /// nothing and records no event. Each version is read from its approved snapshot, else its submitted snapshot, else its draft with
    /// the latest calculation when that is for its current revision. A caller without internal-metrics receives the redacted drafts and
    /// restricted calculations the quote and snapshot reads give them, so no cost, GP or other internal field.
    /// </summary>
    private static IResult VersionDiff(HttpContext ctx, string quoteId, string versionNumber, QuoteStore store, SnapshotStore snapshots)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return denied;
        }
        var query = ctx.Request.Query;
        if (query.Keys.Any(k => k != "against") || query["against"].Count != 1 || !TryVersionNumber(query["against"][0], out int against))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "Send against=<a version number, 1 or more> and nothing else in the query.");
        }
        if (!TryVersionNumber(versionNumber, out int number))
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The version in the path must be a version number, 1 or more.");
        }
        if (number == against)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "A version is not compared with itself: against must name a different version.");
        }
        var q = store.Find(quoteId);
        if (q is null)
        {
            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            var version = q.Versions.FirstOrDefault(x => x.Number == number);
            var other = q.Versions.FirstOrDefault(x => x.Number == against);
            if (version is null || other is null)
            {
                return Problem(StatusCodes.Status404NotFound, "NOT_FOUND", $"Quote {quoteId} has no version {(version is null ? number : against)}.");
            }
            var (newDraft, newCalc, newSource) = VersionContent(version, snapshots);
            var (oldDraft, oldCalc, oldSource) = VersionContent(other, snapshots);
            if (!caller.SeesInternalMetrics)
            {
                (newDraft, oldDraft) = (Mapping.RedactDraft(newDraft), Mapping.RedactDraft(oldDraft));
                (newCalc, oldCalc) = (newCalc is null ? null : Mapping.Restrict(newCalc), oldCalc is null ? null : Mapping.Restrict(oldCalc));
            }
            return Results.Json(new VersionDiffDto(q.QuoteId, number, against, newSource, oldSource,
                Mapping.DraftChanges(oldDraft, newDraft), Mapping.FigureChanges(oldCalc, newCalc)), ApiJson.Options);
        }
    }

    private static bool TryVersionNumber(string? text, out int number) =>
        int.TryParse(text, System.Globalization.NumberStyles.None, System.Globalization.CultureInfo.InvariantCulture, out number) && number >= 1;

    /// <summary>A version as the diff reads it: the approved snapshot, else (while Submitted) the submitted snapshot, else the draft and its current calculation, if any.</summary>
    private static (QuoteDraftDto Draft, CalculationDto? Calculation, string Source) VersionContent(VersionState v, SnapshotStore snapshots)
    {
        string? snapshotId = v.ApprovedSnapshotId ?? (v.Status == VersionStatus.Submitted ? v.SubmittedSnapshotId : null);
        if (snapshotId is not null && snapshots.Find(snapshotId) is { } stored)
        {
            var snap = JsonSerializer.Deserialize<SnapshotDto>(stored.Content, ApiJson.Options)!;
            return (snap.Draft, snap.Calculation, v.ApprovedSnapshotId is not null ? "approved" : "submitted");
        }
        return (v.Draft, v.Latest is { } latest && latest.Revision == v.Revision ? Mapping.ToDto(latest, internalMetrics: true) : null, "draft");
    }

    private static IResult ListDevices(HttpContext ctx, IActiveSources sources)
    {
        if (Catalogue(ctx, sources) is { Error: { } error })
        {
            return error;
        }
        var active = sources.Current!;
        var devices = active.Catalogue.Devices
            .OrderBy(d => d.Sku, StringComparer.Ordinal)
            .Select(d => new CatalogueDeviceDto(d.Sku, d.Model, d.Family, d.Format, d.PrintType, d.TierPool))
            .ToList();
        return Results.Json(new CatalogueDeviceListDto(active.Reference.DeviceSource.Id, devices), ApiJson.Options);
    }

    private static IResult ListDeviceOptions(HttpContext ctx, string sku, IActiveSources sources)
    {
        if (Catalogue(ctx, sources) is { Error: { } error })
        {
            return error;
        }
        var active = sources.Current!;
        if (!active.Reference.TryGetDevice(sku, out _))
        {
            // The message does not echo the path value (it is caller-supplied text).
            return Problem(StatusCodes.Status404NotFound, "SKU_NOT_FOUND", "The active device catalogue has no device with that SKU.");
        }
        var options = active.Catalogue.Options
            .Where(o => string.Equals(o.DeviceSku, sku, StringComparison.Ordinal))
            .OrderBy(o => o.OptionSku, StringComparer.Ordinal)
            .Select(o => new CatalogueOptionDto(o.OptionSku, o.Description, o.MaxQuantity,
                Available: o.Core.Value is not null && o.Growth.Value is not null && o.Scale.Value is not null))
            .ToList();
        return Results.Json(new CatalogueOptionListDto(sku, active.Reference.OptionSource.Id, options), ApiJson.Options);
    }

    private static IResult ListSoftware(HttpContext ctx, IActiveSources sources)
    {
        if (Catalogue(ctx, sources) is { Error: { } error })
        {
            return error;
        }
        var active = sources.Current!;
        var products = active.Catalogue.Software
            .GroupBy(s => s.Product, StringComparer.Ordinal)
            .OrderBy(g => g.Key, StringComparer.Ordinal)
            .Select(g => new CatalogueSoftwareProductDto(g.Key, g.OrderBy(s => s.TermMonths)
                .Select(s => new CatalogueSoftwareTermDto(s.TermMonths, s.Sku, s.Description,
                    Available: s.ListPrice.Value is not null && s.DistiPrice.Value is not null))
                .ToList()))
            .ToList();
        return Results.Json(new CatalogueSoftwareListDto(active.Reference.SoftwareSource.Id, products), ApiJson.Options);
    }

    /// <summary>Catalogue reads: a quote role (as quote reads, gate B04 F-12 part), then an active source set (503 as calculate).</summary>
    private static (Caller? Caller, IResult? Error) Catalogue(HttpContext ctx, IActiveSources sources)
    {
        if (!Authorized(ctx, out var caller, out var denied, QuoteReaders))
        {
            return (null, denied);
        }
        return sources.Current is null
            ? (null, Problem(StatusCodes.Status503ServiceUnavailable, "SOURCES_UNAVAILABLE", SourcesUnavailableWords))
            : (caller, null);
    }

    // ------------------------------------------------------------------ helpers

    private static QuoteDto ToDto(QuoteState q, Caller caller, SnapshotStore snapshots, IServiceProvider services)
    {
        var v = q.Current;
        var permissions = new List<string>();
        bool owner = string.Equals(q.Owner, caller.User, StringComparison.Ordinal);
        if (caller.Is(Roles.Seller) && owner && v.Status == VersionStatus.Draft)
        {
            permissions.AddRange(["edit", "calculate", "submit"]);
        }
        // B444 (MPSCALC-137, K-01): the owner and the submitter holding Approver may approve and reject too (recorded as a self-approval).
        if (caller.Is(Roles.Approver) && v.Status == VersionStatus.Submitted)
        {
            permissions.AddRange(["approve", "reject"]);
        }
        if (caller.Is(Roles.Seller) && v.Status == VersionStatus.Approved)
        {
            permissions.Add("new-version");
        }
        var (lineMarkups, overlayVersion) = LineMarkups(v, caller, services);
        var can = CallerCan(q, caller, snapshots);
        return new QuoteDto
        {
            QuoteId = q.QuoteId,
            QuoteRef = v.Draft.QuoteRef,
            Customer = v.Draft.Customer,
            Status = QuoteEvents.PublicStatus(q, v), // MPSCALC-237: Issued is read, never stored
            VersionId = v.VersionId,
            VersionNumber = v.Number,
            ParentApprovedVersionId = v.ParentApprovedVersionId,
            Revision = v.Revision,
            TermMonths = v.Draft.Assumptions.TermMonths,
            Currency = v.Draft.Assumptions.Currency,
            UpdatedAt = v.UpdatedAt,
            LatestCalculationId = v.Latest?.CalculationId,
            LatestCalculationRevision = v.Latest?.Revision,
            SourceVersions = v.Latest?.Result.Sources.Select(Mapping.Source).ToList(),
            SubmittedSnapshotId = v.SubmittedSnapshotId,
            ApprovedSnapshotId = v.ApprovedSnapshotId,
            RejectionReason = v.RejectionReason,
            Draft = caller.SeesInternalMetrics ? v.Draft : Mapping.RedactDraft(v.Draft),
            Permissions = permissions,
            CallerCan = can,
            SelfApproval = can.Approve ? SelfApprovalMarker(q, v, SubmittedBy(snapshots, v), caller) : null, // B444 (MPSCALC-137)
            OwnerName = q.OwnerName,
            PriceAudit = caller.SeesInternalMetrics && v.PriceAudit.Count > 0 ? [.. v.PriceAudit] : null,
            Versions = q.Versions.Select(x => new VersionSummaryDto(x.VersionId, x.Number, QuoteEvents.PublicStatus(q, x), x.ApprovedSnapshotId)).ToList(),
            LineMarkups = lineMarkups,
            LineMarkupsOverlayVersion = overlayVersion,
            LifecycleEvents = caller.SeesInternalMetrics && q.Events.Count > 0 ? [.. q.Events] : null, // B35 item 2: internal
            Outcome = q.Outcome?.Kind, // B46 D-5
            OutcomeAt = q.Outcome?.At,
            OutcomeByName = q.Outcome?.ByName,
            AcceptanceReference = q.Outcome?.AcceptanceReference, // MPSCALC-237
            AcceptanceDate = q.Outcome?.AcceptanceDate,
        };
    }

    /// <summary>
    /// B30 G-4: the saved purchase draft's per-line effective markup, before calculating: a Draft version, internal-metrics only,
    /// against the active sources and the current overlay (as Calculate would read them). Null otherwise or with no sources.
    /// ADDENDUM-1 J-1: it is a dry run of Calculate itself (same input, date, sources and overlay; nothing is stored), so a line
    /// the engine will not price shows the engine's reason, never a percent. ADDENDUM-1 J-2: with the overlay version it was
    /// resolved at, so a client can tell when the catalogue moved after this answer.
    /// </summary>
    private static (IReadOnlyList<LineMarkupDto>? Markups, int? OverlayVersion) LineMarkups(VersionState v, Caller caller, IServiceProvider services)
    {
        if (!caller.SeesInternalMetrics || v.Status != VersionStatus.Draft || !v.Draft.IsPurchase()
            || services.GetRequiredService<IActiveSources>().Current is not { } active)
        {
            return (null, null);
        }
        var defaults = services.GetRequiredService<PricingDefaults>();
        var overlay = services.GetRequiredService<CatalogueOverlayStore>().Snapshot();
        var catalogue = new MpsCalc.Engine.Reference.PurchaseCatalogue(active.Reference, overlay, active.Catalogue.Supplies);
        var now = services.GetRequiredService<TimeProvider>().GetUtcNow();
        var date = DateOnly.FromDateTime(TimeZoneInfo.ConvertTime(now, Sydney).DateTime);
        CalculationResult? dryRun;
        try
        {
            dryRun = QuoteCalculator.Release1.CalculatePurchase(
                PurchaseMapping.ToEngineInput(v.Draft, date, v.Draft.Assumptions.TargetGrossMargin ?? defaults.TargetGrossMargin, defaults.PurchaseMarkup),
                active.Reference, catalogue);
        }
        catch (ArithmeticException)
        {
            dryRun = null; // as Calculate's INPUT_OUT_OF_RANGE: nothing will be priced
        }
        return (PurchaseMapping.LineMarkups(v.Draft, catalogue, defaults.PurchaseMarkup, dryRun is { Priced: true } ? dryRun : null), overlay.Version);
    }

    /// <summary>
    /// The caller (after act-as) when they hold any of <paramref name="anyRole"/>; otherwise the problem to answer: 401 with no
    /// caller, 400 ACT_AS_INVALID, 403 FORBIDDEN without the role. One resolver for both modes (<see cref="CallerResolver"/>).
    /// </summary>
    internal static bool Authorized(HttpContext ctx, [NotNullWhen(true)] out Caller? caller, [NotNullWhen(false)] out IResult? denied, params string[] anyRole)
    {
        caller = null;
        var (resolved, error) = ctx.RequestServices.GetRequiredService<CallerResolver>().Resolve(ctx);
        if (error is not null)
        {
            denied = error;
            return false;
        }
        var effective = resolved!.Effective;
        if (anyRole.Length > 0 && !anyRole.Any(effective.Is))
        {
            denied = Problem(StatusCodes.Status403Forbidden, "FORBIDDEN", $"This action needs the role {string.Join(" or ", anyRole)} (SEC-RBAC-001).");
            return false;
        }
        caller = effective;
        denied = null;
        return true;
    }

    // ------------------------------------------------------------------ C-12 (F-12): ownership; B444 (K-01): self-approval, audited

    /// <summary>Edit, calculate and submit: the quote's owner only. A quote with no recorded owner is read-only.</summary>
    private static IResult? NotOwner(QuoteState q, Caller caller) =>
        q.Owner is null
            ? Problem(StatusCodes.Status403Forbidden, "NOT_QUOTE_OWNER", "This quote has no recorded owner (it was stored before owners existed), so it is read-only.")
            : string.Equals(q.Owner, caller.User, StringComparison.Ordinal)
                ? null
                : Problem(StatusCodes.Status403Forbidden, "NOT_QUOTE_OWNER", "Only the person who created this quote can edit, calculate or submit it.");

    /// <summary>
    /// B444 (MPSCALC-137): the product owner's ruling 2026-10-16 13:05:46 AEDT, roles card (K-01 / K-18) = a, "All roles + owner
    /// self-approval, audited; accept cost-plus visibility", supersedes C-12's no-self-approval part. Approve and reject no longer
    /// refuse the quote's owner or the version's submitter (as recorded on the version, and in its submitted snapshot); the event
    /// they write carries <c>selfApproval: true</c>. Identity, not role: act-as cannot change it. Null (no marker) for anyone else.
    /// </summary>
    private static bool? SelfApprovalMarker(QuoteState q, VersionState v, string? snapshotSubmitter, Caller caller) =>
        string.Equals(q.Owner, caller.User, StringComparison.Ordinal)
        || string.Equals(v.SubmittedBy, caller.User, StringComparison.Ordinal)
        || string.Equals(snapshotSubmitter, caller.User, StringComparison.Ordinal)
            ? true
            : null;

    /// <summary>Who submitted the version, from its submitted snapshot (written once, checksummed).</summary>
    private static string? SubmittedBy(SnapshotStore snapshots, VersionState v) =>
        v.SubmittedSnapshotId is { } id && snapshots.Find(id) is { } stored
            ? JsonSerializer.Deserialize<SnapshotDto>(stored.Content, ApiJson.Options)!.CreatedBy
            : null;

    // ------------------------------------------------------------------ the rules callerCan and the endpoints share (ADDENDUM-2)

    private static IResult? NotEditable(VersionState v) =>
        v.Status == VersionStatus.Draft ? null
            : Problem(StatusCodes.Status409Conflict, "QUOTE_NOT_EDITABLE", $"Version {v.Number} is {v.Status}; only a Draft can change (FR-REV-009, SEC-RBAC-005). Create a new version instead.");

    private static IResult? NotCalculable(VersionState v) =>
        v.Status == VersionStatus.Draft ? null
            : Problem(StatusCodes.Status409Conflict, "QUOTE_NOT_EDITABLE", $"Version {v.Number} is {v.Status}; its calculation is locked in its snapshot.");

    private static IResult? NotSubmittable(VersionState v) =>
        v.Status == VersionStatus.Draft ? null
            : Problem(StatusCodes.Status409Conflict, "INVALID_STATE", $"Version {v.Number} is {v.Status}; only a Draft can be submitted.");

    /// <summary>The latest calculation is for the current revision (and is <paramref name="calculationId"/>, when given), priced, with no Blocking issue.</summary>
    private static IResult? NoSubmittableCalculation(VersionState v, string? calculationId)
    {
        if (v.Latest is not { } calc)
        {
            return Problem(StatusCodes.Status409Conflict, "NO_CALCULATION", "Calculate the draft before submitting it (FR-REV-001).");
        }
        if (calc.Revision != v.Revision || (calculationId is not null && calc.CalculationId != calculationId))
        {
            return Problem(StatusCodes.Status409Conflict, "STALE_CALCULATION", $"The latest calculation is for revision {calc.Revision}; the draft is at revision {v.Revision}. Recalculate (API-CON-003).");
        }
        if (!calc.Result.Priced || calc.Result.HasBlockingIssues)
        {
            int n = calc.Result.Issues.Count(i => i.Severity == IssueSeverity.Blocking);
            return Problem(StatusCodes.Status409Conflict, "BLOCKING_ISSUES", $"The calculation has {n} blocking issue(s); resolve them before submitting (FR-REV-008).");
        }
        return null;
    }

    /// <summary>
    /// B309 T-V0-4 (MPSCALC-234; V-31): approve's twin of the check submit makes. The snapshot's calculation is Blocked or holds a
    /// Blocking issue: the same code as submit (409 BLOCKING_ISSUES), with words that fit approving. Through the API a submitted
    /// calculation never holds one (submit refuses it first), so this guards a snapshot stored by other means.
    /// </summary>
    private static IResult? SubmittedBlocked(CalculationDto calculation)
    {
        int n = calculation.Issues.Count(i => i.Severity == nameof(IssueSeverity.Blocking));
        return calculation.Status != "Succeeded" || n > 0
            ? Problem(StatusCodes.Status409Conflict, "BLOCKING_ISSUES",
                $"The submitted calculation has {n} blocking issue(s), so it cannot be approved (FR-REV-008). Reject it so the seller can resolve them and submit again.")
            : null;
    }

    private static IResult? NotSubmitted(VersionState v, string verb) =>
        v.Status == VersionStatus.Submitted && v.SubmittedSnapshotId is not null ? null
            : Problem(StatusCodes.Status409Conflict, "INVALID_STATE", $"Version {v.Number} is {v.Status}; only a Submitted version can be {verb}.");

    /// <summary>
    /// What THIS caller may do to the current version now, from the same functions the endpoints call, in the same order (role,
    /// then identity, then state): when a member is false, the operation answers 403 or 409.
    /// </summary>
    private static CallerCanDto CallerCan(QuoteState q, Caller caller, SnapshotStore snapshots)
    {
        var v = q.Current;
        bool ownerSeller = caller.Is(Roles.Seller) && NotOwner(q, caller) is null;
        return new CallerCanDto(
            Edit: ownerSeller && NotEditable(v) is null,
            Calculate: ownerSeller && NotCalculable(v) is null,
            Submit: ownerSeller && NotSubmittable(v) is null && NoSubmittableCalculation(v, null) is null,
            Approve: caller.Is(Roles.Approver) && NotSubmitted(v, "approved") is null // B444 (K-01): the owner and the submitter too
                && v.SubmittedSnapshotId is { } submittedId && snapshots.Find(submittedId) is { } stored
                && JsonSerializer.Deserialize<SnapshotDto>(stored.Content, ApiJson.Options) is { } submitted
                && SubmittedBlocked(submitted.Calculation) is null,
            RecordOutcome: QuoteReaders.Any(caller.Is) && NotOutcomeRecorder(q, caller) is null && NotOutcomeRecordable(q) is null,
            CorrectOutcome: caller.Is(Roles.Approver) && q.Outcome is not null); // B444 (MPSCALC-172): as POST …/outcome/correction
    }

    // ------------------------------------------------------------------ B46 D-5: the outcome rules (callerCan and POST …/outcome share them)

    /// <summary>The quote's owner (identity: act-as cannot change it) or any caller holding Approver. An ownerless quote: Approver only.</summary>
    private static IResult? NotOutcomeRecorder(QuoteState q, Caller caller) =>
        QuoteFigures.IsOwner(q, caller) || caller.Is(Roles.Approver) ? null
            : Problem(StatusCodes.Status403Forbidden, "OUTCOME_FORBIDDEN", "Only the quote's owner or an Approver can record its outcome.");

    /// <summary>Only on an Approved current version, and only once.</summary>
    private static IResult? NotOutcomeRecordable(QuoteState q) =>
        q.Outcome is not null
            ? Problem(StatusCodes.Status409Conflict, "OUTCOME_ALREADY_RECORDED", OutcomeAlreadyRecordedWords)
            : q.Current.Status == VersionStatus.Approved && q.Current.ApprovedSnapshotId is not null ? null
                : Problem(StatusCodes.Status409Conflict, "OUTCOME_NOT_APPROVED", $"Version {q.Current.Number} is {q.Current.Status}; an outcome is recorded on an Approved version only.");

    /// <summary>B444 (MPSCALC-172): a correction needs a recorded outcome, and a value that differs from it.</summary>
    private static IResult? NotOutcomeCorrectable(QuoteState q, string corrected) =>
        q.Outcome is not { } o
            ? Problem(StatusCodes.Status409Conflict, "OUTCOME_NOT_RECORDED", OutcomeNotRecordedWords)
            : o.Kind == corrected
                ? Problem(StatusCodes.Status409Conflict, "OUTCOME_UNCHANGED", OutcomeUnchangedWords(o.Kind))
                : null;

    // WORDS-PENDING B444: new and changed error words (MPSCALC-172), held for the product owner's words gate (K-02); not shipped until ruled.
    private const string OutcomeAlreadyRecordedWords = "This quote's outcome is already recorded. An Approver can correct it, with a reason.";
    private const string CorrectionOutcomeWords = "outcome must be won, lost or cleared.";
    private const string CorrectionReasonWords = "A correction needs a reason of 1 to 2000 characters.";
    private const string OutcomeNotRecordedWords = "This quote has no recorded outcome to correct.";

    // WORDS-PENDING B2435: new error words (MPSCALC-237, MPSCALC-274), held for the product owner's word pack before any hosted deploy (C-45).
    private const string AcceptanceWithWonOnlyWords = "An acceptance reference and date are recorded with Won only.";
    private const string AcceptancePairWords = "Send an acceptance reference and an acceptance date together, or neither.";
    private const string AcceptanceReferenceWords = "An acceptance reference is 1 to 100 characters, with no control character.";
    private const string AuthorisationReferenceWords = "An authorisation reference is at most 100 characters, with no control character.";
    // END WORDS-PENDING B2435

    /// <summary>MPSCALC-237 and MPSCALC-274: the longest acceptance or authorisation reference, in UTF-16 code units.</summary>
    private const int MaxReferenceLength = 100;
    private static string OutcomeUnchangedWords(string kind) => $"This quote's outcome is already {kind}; a correction must change it.";
    // END WORDS-PENDING B444

    // ------------------------------------------------------------------ C-12 (F-13): GST fixed by the server

    /// <summary>AU GST (C-12): fixed by the server. A draft may leave <c>taxRate</c> out or send exactly this value.</summary>
    public const decimal AuGstRate = 0.1m;

    private static IResult? TaxRateFixed(QuoteDraftDto draft) =>
        draft.Assumptions.TaxRate is decimal rate && rate != AuGstRate
            ? Problem(StatusCodes.Status400BadRequest, "TAX_RATE_FIXED", "GST is fixed at 10% (0.1) by the server. Leave assumptions.taxRate out, or send 0.1.")
            : null;

    /// <summary>The draft as stored: the tax rate is always the server's.</summary>
    private static QuoteDraftDto WithServerTax(QuoteDraftDto draft) =>
        draft with { Assumptions = draft.Assumptions with { TaxRate = AuGstRate } };

    internal static async Task<(T? Value, IResult? Error)> Read<T>(HttpRequest request) where T : class
    {
        if (!request.HasJsonContentType())
        {
            // The contract accepts application/json only (gate B04 F-10: text/plain was parsed and accepted).
            return (null, Problem(StatusCodes.Status415UnsupportedMediaType, "UNSUPPORTED_MEDIA_TYPE", "The request body must be application/json."));
        }
        try
        {
            var value = await JsonSerializer.DeserializeAsync<T>(request.Body, ApiJson.Options);
            return value is null ? (null, Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The request body is empty.")) : (value, null);
        }
        catch (JsonException ex)
        {
            return (null, BodyRefused(ex));
        }
    }

    /// <summary>Test seam: runs inside the create audit, before the quote is stored; null in production (no entries, no behaviour).</summary>
    internal static Func<QuoteDraftDto, IEnumerable<(string Field, string? Old, string? New)>>? CreateAuditSeam { get; set; }

    private const string BodyRefusedPrefix = "The request body does not match the contract: ";

    /// <summary>The 400 for a body that is valid JSON but not a JSON object (a string, a number, an array, true): there is no field to name.</summary>
    internal const string BodyNotAJsonObject = "The request body must be a JSON object that holds only fields the contract has.";

    /// <summary>
    /// The 400 for a body the reader cannot map, in plain words: the field's path in the API's own spelling (<c>draft.bomLines[0].quantity</c>)
    /// and what is wrong with it, never a .NET type or a byte position. The words never echo a value the caller sent, and name a member
    /// the contract does not have only when its name is a short identifier.
    /// </summary>
    internal static IResult BodyRefused(JsonException ex)
    {
        if (ex.GetType() != typeof(JsonException) || ex.InnerException?.GetType().Name == "JsonReaderException")
        {
            // The reader's own syntax errors are a derived type, or the base type wrapping one (with a path); the mapping failures below are the base type alone.
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The request body is not valid JSON.");
        }
        string path = ex.Path is { Length: > 1 } p ? p[1..].TrimStart('.') : "";
        string message = ex.Message;
        string? words = null;
        if (path.Length > 0 && message.StartsWith(ApiJson.EnumNameRefused, StringComparison.Ordinal))
        {
            words = $"{path} is not exactly one of the names the contract lists.";
        }
        else if (path.Length > 0 && message.StartsWith(ApiJson.DecimalRefused, StringComparison.Ordinal))
        {
            words = $"{path} must be a decimal number or a decimal string such as \"12.50\".";
        }
        else if (message.StartsWith("The JSON property '", StringComparison.Ordinal))
        {
            // The member's name is the caller's text. It is named only when it is a short identifier that the reader also wrote as the
            // path's last segment (a cut name, e.g. at an apostrophe, never matches); any other name, and a name the message does not
            // let us read at all (empty, or starting with an apostrophe), is never printed, and the answer names the parent's path
            // instead, or at the root, where there is no parent, the body as a whole.
            if (QuotedAfter(message, "The JSON property '") is { } unknown && IsShortIdentifier(unknown)
                && (path == unknown || path.EndsWith("." + unknown, StringComparison.Ordinal)))
            {
                words = $"{path} is not a field the contract has.";
            }
            else if (ParentPath(path) is { Length: > 0 } parent)
            {
                words = $"{parent} is not valid.";
            }
            else
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", BodyNotAJsonObject);
            }
        }
        else if (QuotedAfter(message, "missing required properties including: '") is { } missing)
        {
            // Tested only after the member-name branch: the reader's message for a member the contract does not have quotes the
            // caller's name, which can itself hold this wording. Here the path and the name are the contract's own.
            words = $"{(path.Length == 0 ? "" : path + ".")}{missing} is required.";
        }
        else if (message.StartsWith("The JSON value could not be converted", StringComparison.Ordinal))
        {
            if (path.Length == 0)
            {
                // The body itself is a string, a number, an array or a boolean: every request body is an object.
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", BodyNotAJsonObject);
            }
            words = $"{path} has a value of the wrong type.";
        }
        else if (path.Length > 0)
        {
            words = $"{path} is not valid.";
        }
        return words is null
            ? Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The request body is not valid JSON.")
            : Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", BodyRefusedPrefix + words);
    }

    /// <summary>1 to 40 characters, each an ASCII letter, digit or underscore: the only member names an answer may print.</summary>
    private static bool IsShortIdentifier(string name) =>
        name.Length is >= 1 and <= 40 && name.All(c => char.IsAsciiLetterOrDigit(c) || c == '_');

    /// <summary>
    /// The path of the object holding an unknown member, from the reader's path to the member itself. The reader writes the member as
    /// <c>.name</c>, or as <c>['name']</c> when the name holds a dot, a bracket, a quote, a space or a line break; the parent's own
    /// segments are the contract's names and indices (no request member is a map keyed by caller text), so the first <c>['</c> starts
    /// the member, and otherwise the last dot does.
    /// </summary>
    private static string ParentPath(string path)
    {
        int bracket = path.IndexOf("['", StringComparison.Ordinal);
        if (bracket >= 0)
        {
            return path[..bracket];
        }
        int dot = path.LastIndexOf('.');
        return dot >= 0 ? path[..dot] : "";
    }

    /// <summary>The text between <paramref name="lead"/> (which ends in an opening quote) and the next quote, or <c>null</c> when <paramref name="message"/> does not hold it.</summary>
    private static string? QuotedAfter(string message, string lead)
    {
        int start = message.IndexOf(lead, StringComparison.Ordinal);
        if (start < 0)
        {
            return null;
        }
        start += lead.Length;
        int end = message.IndexOf('\'', start);
        return end > start ? message[start..end] : null;
    }

    private static IResult? Validate(QuoteDraftDto draft)
    {
        // A null assumptions block or a null list entry is a 400 of its own: every check below walks these lists.
        var shape = PurchaseValidation.NullEntries(draft);
        if (shape.Count > 0)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.", shape);
        }
        var errors = new List<string>();
        if (!IsCurrencyCode(draft.Assumptions.Currency))
        {
            errors.Add("assumptions.currency must be an ISO 4217 code such as AUD.");
        }
        if ((draft.Fleet?.Count ?? 0) > MaxFleetLines)
        {
            errors.Add($"fleet has more than {MaxFleetLines} lines.");
        }
        if ((draft.Hardware?.Count ?? 0) > MaxBomLines || (draft.Software?.Count ?? 0) > MaxBomLines)
        {
            errors.Add($"hardware and software may hold at most {MaxBomLines} lines each.");
        }
        if (draft.QuoteRef?.Length > 100 || draft.Customer?.Length > 200)
        {
            errors.Add("quoteRef is at most 100 UTF-16 code units (an emoji counts as two) and customer at most 200.");
        }
        // Gate B04 F-11: NUL and other control characters were stored and would flow into exports. Names say where, never what.
        var text = new List<(string Name, string? Value)>
        {
            ("quoteRef", draft.QuoteRef), ("customer", draft.Customer), ("accountManager", draft.AccountManager), ("deliverySite", draft.DeliverySite),
        };
        text.AddRange((draft.Fleet ?? []).SelectMany(f => new[] { ($"fleet[{f.LineNumber}].site", f.Site), ($"fleet[{f.LineNumber}].deviceSku", f.DeviceSku) }));
        text.AddRange((draft.Hardware ?? []).Select((h, i) => ($"hardware[{i}].optionSku", h.OptionSku)));
        text.AddRange((draft.Software ?? []).Select((sw, i) => ($"software[{i}].product", sw.Product)));
        errors.AddRange(text.Where(t => HasControlCharacter(t.Value, allowLineBreaks: false)).Select(t => $"{t.Name} contains a control character.").Take(PurchaseValidation.MaxWalkEntriesListed));
        // B309 T-V0-1 (MPSCALC-232): the opportunity. Bounds as customer's, and notes are multi-line text like a reason.
        if (draft.AccountManager?.Length > 200 || draft.DeliverySite?.Length > 200)
        {
            errors.Add("accountManager and deliverySite are at most 200 UTF-16 code units each (an emoji counts as two).");
        }
        if (draft.OpportunityNotes?.Length > MaxOpportunityNotes)
        {
            errors.Add($"opportunityNotes is at most {MaxOpportunityNotes} UTF-16 code units (an emoji counts as two).");
        }
        if (HasControlCharacter(draft.OpportunityNotes, allowLineBreaks: true))
        {
            errors.Add("opportunityNotes contains a control character (line breaks and tabs are allowed).");
        }
        // B37 K-3 (gate B36): the price audit and the proposal find a fleet line by its number, and the engine blocks a repeated
        // one (INVALID FLEET LINE NUMBER), so a draft that repeats a number is refused before anything is stored or audited.
        errors.AddRange((draft.Fleet ?? []).GroupBy(f => f.LineNumber).Where(g => g.Count() > 1)
            .Select(g => $"fleet[{g.Key}].lineNumber is used by more than one fleet line; each line needs its own number.").Take(PurchaseValidation.MaxWalkEntriesListed));
        errors.AddRange(PurchaseValidation.Errors(draft)); // B17
        return errors.Count == 0 ? null : Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.", errors);
    }

    /// <summary>Target GP is an internal input (gate B04 F-1): only a caller with internal-metrics may send it.</summary>
    private static IResult? InternalInputs(QuoteDraftDto draft, Caller caller) =>
        draft.Assumptions.TargetGrossMargin is not null && !caller.SeesInternalMetrics
            ? Problem(StatusCodes.Status403Forbidden, "INTERNAL_INPUT_FORBIDDEN",
                $"assumptions.targetGrossMargin is an internal input; it needs the {Roles.InternalMetrics} permission (SEC-RBAC-002). Leave it out to use the server default.")
            : null;

    /// <summary>The technical bounds above (gate B04 F-6), and 0 as the floor of a fleet line's quantity, page counts and click overrides
    /// (MPSCALC-105, MPS-5). Other negative values stay the engine's Blocking issues.</summary>
    private static IResult? InRange(QuoteDraftDto draft)
    {
        var errors = new List<string>();
        void Check(string name, decimal? value, decimal max)
        {
            if (value is decimal v && Math.Abs(v) > max)
            {
                errors.Add($"{name} is beyond the technical limit of {max.ToString(System.Globalization.CultureInfo.InvariantCulture)}.");
            }
        }
        void CheckInt(string name, int? value, int max)
        {
            if (value is int v && Math.Abs((long)v) > max)
            {
                errors.Add($"{name} is beyond the technical limit of {max}.");
            }
        }
        var a = draft.Assumptions;
        Check("assumptions.annualFinanceRate", a.AnnualFinanceRate, MaxRate);
        Check("assumptions.annualEscalation", a.AnnualEscalation, MaxRate);
        if (a.ServiceCosts is { } sc)
        {
            Check("assumptions.serviceCosts.a4FixedServicePerDeviceMonth", sc.A4FixedServicePerDeviceMonth, MaxMoney);
            Check("assumptions.serviceCosts.a4MonoReservePerClick", sc.A4MonoReservePerClick, MaxMoney);
            Check("assumptions.serviceCosts.a4ColourReservePerClick", sc.A4ColourReservePerClick, MaxMoney);
            Check("assumptions.serviceCosts.a3FixedServicePerDeviceMonth", sc.A3FixedServicePerDeviceMonth, MaxMoney);
            Check("assumptions.serviceCosts.a3MonoReservePerClick", sc.A3MonoReservePerClick, MaxMoney);
            Check("assumptions.serviceCosts.a3ColourReservePerClick", sc.A3ColourReservePerClick, MaxMoney);
            Check("assumptions.serviceCosts.otherRecurringSoftwareCostPerDeviceMonth", sc.OtherRecurringSoftwareCostPerDeviceMonth, MaxMoney);
            Check("assumptions.serviceCosts.installFreightPerDevice", sc.InstallFreightPerDevice, MaxMoney);
        }
        // MPSCALC-105 (gate B84 E-4) and MPS-5 (C-23, "Refuse below 0"): these fields have a lower bound of 0. "-0" is the decimal
        // zero (it compares equal to 0) and is accepted as 0.
        void NotNegative(string name, decimal? value)
        {
            if (value is decimal v && v < 0m)
            {
                errors.Add($"{name} is below 0; enter 0 or more.");
            }
        }
        // C-62: a field already refused as below 0 gets no second line for the technical limit (at the decimal minimum both are true).
        void CheckUnlessBelowZero(string name, decimal? value, decimal max)
        {
            if (value is not < 0m)
            {
                Check(name, value, max);
            }
        }
        foreach (var f in draft.Fleet ?? [])
        {
            string at = $"fleet[{f.LineNumber}]";
            NotNegative($"{at}.quantity", f.Quantity);
            NotNegative($"{at}.monoPagesPerDeviceMonth", f.MonoPagesPerDeviceMonth);
            NotNegative($"{at}.colourPagesPerDeviceMonth", f.ColourPagesPerDeviceMonth);
            NotNegative($"{at}.monoClickOverride", f.MonoClickOverride);
            NotNegative($"{at}.colourClickOverride", f.ColourClickOverride);
            CheckUnlessBelowZero($"{at}.quantity", f.Quantity, MaxQuantity);
            CheckUnlessBelowZero($"{at}.monoPagesPerDeviceMonth", f.MonoPagesPerDeviceMonth, MaxPagesPerDeviceMonth);
            CheckUnlessBelowZero($"{at}.colourPagesPerDeviceMonth", f.ColourPagesPerDeviceMonth, MaxPagesPerDeviceMonth);
            Check($"{at}.baseChargeOverride", f.BaseChargeOverride, MaxMoney);
            CheckUnlessBelowZero($"{at}.monoClickOverride", f.MonoClickOverride, MaxMoney);
            CheckUnlessBelowZero($"{at}.colourClickOverride", f.ColourClickOverride, MaxMoney);
        }
        // B309 T-V0-1: the quote-level device count is 0 or more, and within the technical limit (the words of NotNegative above).
        if (draft.OpportunityDeviceCount is int opportunityDevices)
        {
            if (opportunityDevices < 0)
            {
                errors.Add("opportunityDeviceCount is below 0; enter 0 or more.");
            }
            else
            {
                CheckInt("opportunityDeviceCount", opportunityDevices, MaxOpportunityDevices);
            }
        }
        foreach (var (h, i) in (draft.Hardware ?? []).Select((h, i) => (h, i)))
        {
            CheckInt($"hardware[{i}].quantityPerDevice", h.QuantityPerDevice, MaxQuantityPerDevice);
        }
        foreach (var (sw, i) in (draft.Software ?? []).Select((sw, i) => (sw, i)))
        {
            CheckInt($"software[{i}].quantityPerDevice", sw.QuantityPerDevice, MaxQuantityPerDevice);
        }
        errors.AddRange(PurchaseValidation.OutOfRange(draft)); // B17
        // MPSCALC-213 (Kam's card mpscalc-negative-input-headline-1017 = a): when every entry is a below-0 entry (NotNegative's
        // words above), the headline says so; any value beyond a technical limit keeps the technical-limits headline.
        string detail = errors.TrueForAll(e => e.EndsWith(" is below 0; enter 0 or more.", StringComparison.Ordinal))
            ? "Some values are below 0."
            : "The draft has values beyond the technical limits.";
        return errors.Count == 0 ? null : Problem(StatusCodes.Status400BadRequest, "INPUT_OUT_OF_RANGE", detail, errors);
    }

    /// <summary>
    /// True when <paramref name="value"/> holds a control character (C0, DEL or C1). Multi-line free text (a reason, a comment)
    /// may hold line breaks and tabs; single-line fields may not.
    /// </summary>
    internal static bool HasControlCharacter(string? value, bool allowLineBreaks) =>
        value is not null && value.Any(c => char.IsControl(c) && !(allowLineBreaks && c is ('\r' or '\n' or '\t')));

    private static bool IsCurrencyCode(string? code)
    {
        try
        {
            return code is not null && !new CurrencyCode(code).IsMissing;
        }
        catch (ArgumentException)
        {
            return false;
        }
    }

    // MPSCALC-175 ([B42-L6]): the two remedies, the importer + restart and, with the source store on, the Administrator's
    // stage-validate-activate route (docs/API.md "Source lifecycle").
    private const string SourcesUnavailableWords =
        "No active source versions are loaded. Import the price books into the reference store (mpscalc-import) and restart, "
        + "or, with the source store on, an Administrator stages, validates and activates a version (/api/v1/admin/sources).";

    /// <summary>
    /// MPSCALC-171, ruled MPS-6 (C-23 (a), "No: block with 'Add at least one device'"): a quote with no lines (rental: no fleet
    /// line; purchase: no BOM line) is not calculated and produces no proposal. It may still be saved while it is being edited.
    /// </summary>
    internal static bool IsEmpty(QuoteDraftDto draft) =>
        draft.QuoteMode == QuoteModeDto.Purchase ? (draft.BomLines?.Count ?? 0) == 0 : (draft.Fleet?.Count ?? 0) == 0;

    private static IResult EmptyQuote(int status, string code) => Problem(status, code, "Add at least one device.");

    /// <summary>
    /// A deal-usage purchase quote (one that carries <c>usage</c>) is counted by its device lines that are not optional and not credit
    /// (X-25, the same definition the proposal's usage rows use). One with none prices no usage and would print no rate, so it is
    /// blocked like the empty quote, with its words. A rental quote and a purchase quote without usage are not judged here.
    /// </summary>
    private static bool NoCountedDevice(QuoteDraftDto draft, MpsCalc.Engine.Results.PurchaseResult purchase) =>
        draft.Usage is not null
        && !purchase.Lines.Any(l => l.ItemClass == MpsCalc.Engine.Input.ItemClass.Device && !l.Optional && !l.Credit);

    private static bool NoCountedDevice(QuoteDraftDto draft, PurchaseResultDto purchase) =>
        draft.Usage is not null
        && !purchase.Lines.Any(l => l.ItemClass == ItemClassDto.Device && !l.Optional && !l.Credit);

    private static IResult Stale(VersionState v) =>
        Problem(StatusCodes.Status409Conflict, "STALE_REVISION", $"The draft is at revision {v.Revision}. Reload and reapply your change (API-CON-001).");

    private static IResult NotFound(string quoteId) => Problem(StatusCodes.Status404NotFound, "NOT_FOUND", $"No quote {quoteId}.");

    private static IResult Problem(int status, string code, string detail, IReadOnlyList<string>? errors = null) =>
        ApiProblem.Of(status, code, detail, errors);
}

/// <summary>
/// MPSCALC-170 clause 1 (the product owner's 2026-11-15 ruling: fleetLineId, screen unchanged): each fleet line's own id, so the price
/// audit follows a line that is renumbered. Opaque (<c>fl_</c> and 32 lower-hex characters), unique within one draft, scoped to one
/// quote. The server assigns every id: a caller can neither choose one nor make two lines share one, and nothing is refused for it.
/// The audit and every screen keep naming a line by its number.
/// </summary>
public static class FleetLineIds
{
    private const string Prefix = "fl";

    /// <summary>Create: every line gets a new id; an id the caller sent is not kept (there is no stored version to hold it).</summary>
    public static QuoteDraftDto Assign(QuoteDraftDto draft)
    {
        ArgumentNullException.ThrowIfNull(draft);
        if (draft.Fleet is not { Count: > 0 } fleet)
        {
            return draft;
        }
        var taken = new HashSet<string>(StringComparer.Ordinal);
        return draft with { Fleet = [.. fleet.Select(f => f with { FleetLineId = New(taken) })] };
    }

    /// <summary>
    /// Save (and duplicate, against the source): for each sent line in order, an id <paramref name="stored"/> holds that no earlier sent
    /// line took is kept; otherwise the line takes the id of a stored line with the same number that no sent line took (an identical
    /// line first, then in order, as the audit paired lines by number before); otherwise a new id. An unknown or repeated id is no id.
    /// Runs before the unchanged-draft check, so a draft saved back without ids is still the same draft.
    /// </summary>
    public static QuoteDraftDto Keep(QuoteDraftDto sent, QuoteDraftDto stored)
    {
        ArgumentNullException.ThrowIfNull(sent);
        ArgumentNullException.ThrowIfNull(stored);
        if (sent.Fleet is not { Count: > 0 } fleet)
        {
            return sent;
        }
        var olds = (stored.Fleet ?? []).Where(o => !string.IsNullOrEmpty(o.FleetLineId)).ToList();
        var held = olds.Select(o => o.FleetLineId!).ToHashSet(StringComparer.Ordinal);
        var taken = new HashSet<string>(StringComparer.Ordinal);
        var ids = new string?[fleet.Count];
        for (int i = 0; i < fleet.Count; i++)
        {
            if (fleet[i].FleetLineId is { Length: > 0 } s && held.Contains(s) && taken.Add(s))
            {
                ids[i] = s;
            }
        }
        foreach (bool identicalOnly in new[] { true, false })
        {
            for (int i = 0; i < fleet.Count; i++)
            {
                if (ids[i] is not null)
                {
                    continue;
                }
                var match = olds.FirstOrDefault(o => o.LineNumber == fleet[i].LineNumber && !taken.Contains(o.FleetLineId!)
                    && (!identicalOnly || PriceAudit.SameFleetLine(o, fleet[i])));
                if (match is not null)
                {
                    ids[i] = match.FleetLineId;
                    taken.Add(match.FleetLineId!);
                }
            }
        }
        for (int i = 0; i < fleet.Count; i++)
        {
            ids[i] ??= New(taken);
        }
        return sent with { Fleet = [.. fleet.Select((f, i) => f with { FleetLineId = ids[i] })] };
    }

    /// <summary>
    /// Read of a stored version: a line with no id (a quote stored before the id) gets one worked out from what is stored, the quote's
    /// id, the line's number and how many earlier lines share that number, so every read of the same bytes (a restart included) gives
    /// the same ids, and every version of the quote the same id at the same number. An id already stored is kept. The draft is
    /// returned unchanged when every line already has its own id; the document is not rewritten (the next save writes the ids).
    /// </summary>
    public static QuoteDraftDto WorkedOut(string quoteId, QuoteDraftDto draft)
    {
        ArgumentNullException.ThrowIfNull(quoteId);
        ArgumentNullException.ThrowIfNull(draft);
        if (draft.Fleet is not { Count: > 0 } fleet)
        {
            return draft;
        }
        var taken = new HashSet<string>(StringComparer.Ordinal);
        var ids = fleet.Select(f => f.FleetLineId is { Length: > 0 } s && taken.Add(s) ? s : null).ToArray();
        if (ids.All(i => i is not null))
        {
            return draft;
        }
        for (int i = 0; i < fleet.Count; i++)
        {
            if (ids[i] is not null)
            {
                continue;
            }
            int occurrence = fleet.Take(i).Count(f => f.LineNumber == fleet[i].LineNumber);
            for (int attempt = 0; ids[i] is null; attempt++)
            {
                string derived = Derived(quoteId, fleet[i].LineNumber, occurrence, attempt);
                if (taken.Add(derived))
                {
                    ids[i] = derived;
                }
            }
        }
        return draft with { Fleet = [.. fleet.Select((f, i) => f with { FleetLineId = ids[i] })] };
    }

    /// <summary>SHA-256 over the quote id and three big-endian integers, written as a minted id is (no number, name or price shows).</summary>
    private static string Derived(string quoteId, int lineNumber, int occurrence, int attempt)
    {
        byte[] id = Encoding.UTF8.GetBytes(quoteId);
        byte[] input = new byte[id.Length + 12];
        id.CopyTo(input, 0);
        BinaryPrimitives.WriteInt32BigEndian(input.AsSpan(id.Length), lineNumber);
        BinaryPrimitives.WriteInt32BigEndian(input.AsSpan(id.Length + 4), occurrence);
        BinaryPrimitives.WriteInt32BigEndian(input.AsSpan(id.Length + 8), attempt);
        return $"{Prefix}_{Convert.ToHexStringLower(SHA256.HashData(input), 0, 16)}";
    }

    private static string New(HashSet<string> taken)
    {
        string id;
        do
        {
            id = QuoteStore.NewId(Prefix);
        }
        while (!taken.Add(id));
        return id;
    }
}
