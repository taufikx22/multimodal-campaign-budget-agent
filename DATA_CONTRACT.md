# Campaign data contract

[Problem](problem_statement.md) · [JSON guide](dataset/output_json.md) · [Submission](SUBMISSION.md)

The published output and evidence rules govern. Counts below describe this checkout. Selection policies and validation conventions beyond the published rules are project interpretations. No scored plans were generated.

## Request population

Both CSVs use this header.

```text
case_id,campaign_id,question,as_of,decision_deadline,budget_usd,objective,success_event,outcome_value_usd,incentive_cost_usd,secondary_metric,secondary_operator,secondary_limit_pct
```

IDs and names are strings. Preserve case and leading zeros. Dates are ISO calendar dates. Parse money and percent as decimals. Empty value or incentive fields mean unspecified. Read the complete question including account notes. Map the embedded campaign ID in each of 30 Markdown briefs to the file, then read audience, attribution, qualifying unit, exclusions, deadlines, total and test allowance. Request-specific terms can change the brief objective, geography or denominator.

500 unique scored IDs across 30 campaigns and 133 cutoffs from 2026-01-13 to 2026-12-20. Budgets $120–215. Samples have 37 disjoint IDs including case_636 and case_637. Never generate IDs by range. Each request is independent.

| Objective | Scored | Sample | Direction |
|---|---:|---:|---|
| cost_per_outcome |418|34|Minimize USD per qualifying outcome|
| net_value |52|2|Maximize contribution after spend|
| max_confirmed_outcomes |30|1|Maximize qualifying count within budget|

33 scored secondary names, 490 ceilings and 10 floors. See the dictionary below. Overlapping investigation groups include 96 scored cases with recorded comparisons, 248 with ad limits, 26 with segment reports, 57 named reference extracts, 40 questions with minimum confirmed outcome thresholds, 34 draft creative questions, 20 explicitly conditional on settled zero, 18 mentioning shared caps, 14 with “per arm” in the question, 10 indivisible no-partial block requests, 10 whole-outcome incentive reservations and two fixed rollout menus. Use these counts for discovery only. Requests also ask for breakdowns, operational eligibility, attribution, headroom, revisions and alternative tests. Never route by ID or opening words.

## Retrieval and cardinality

- Attach all eight files read-only to an in-memory SQLite connection. Preindex small maps once per release fingerprint. Use case → scopes → deliveries → lists of reports by delivery, comparisons by delivery then full comparison, and limits by (scope, ad). Index ads and briefs by ID. Preserve history internally and restrict every tool response to the case and cutoff. Avoid repeated scans and joins multiplying snapshots, spend and segment counts.
- Join request.case_id to case_scopes.case_id. 1,066 scored scopes, 128 sample and 45 peer. Three unused scopes are ineligible. Join scope_id to delivery_report and ad_id to ads. Check ads.campaign_id against the brief. All linked client deliveries match. Scored deliveries include 1,117 eligible and 467 ineligible before further checks. Ten repeated (scope, ad, date) groups, no exact delivery payload duplicates excluding ID. Keep delivery IDs separate until pooling is justified.
- 207 campaign ads and 14 peer ads. Peer scopes have null case, eligibility and cap. The peer campaign ID links to the relevant client. Retrieve named references by exact delivery ID and validate linkage. Among 57 named extracts, 40 are same-case client deliveries and 17 are peer. Never fund peers. Compare goal, event definition, audience, channel, attribution and observation windows, maturity and denominators before benchmarking. Incomparable peers can still inspire cited edits.
- Report, test and segment tables reference delivery_id. Join ad_limits on both scope_id and ad_id. All 792 limits match delivered pairs. SQLite also enforces unique (campaign_id, ad_id), (delivery_id, event, reported_on) and (delivery_id, metric, reported_on) in their respective tables. No duplicate segment windows within a delivery. Preserve all assigned deliveries even if outside the current rollout choices.

## Time and evidence

1. Historical eligibility is inclusive through as_of. Require delivery_date and each record's reported_on at or before cutoff. All client deliveries are timely here. Scored cases contain 54 later outcome-table rows and 11 later secondary rows. Exclude them before ranking or exposing evidence. decision_deadline governs action, never extends evidence. A known future test schedule or pending settlement is usable for timing only.
2. Match stage=outcome and the exact success_event. Funnel events explain attrition. Read measurement_definition for signed reconciliation, deduplication, draft rows, partial coverage, placeholders and conflicting windows. Select the latest applicable authoritative snapshot per delivery and event within the required definition. A later operational export cannot displace a required signed review (case_164). Signed corrections may decrease counts. Never sum cumulative snapshots. 167 repeated delivery/event keys and 76 repeated delivery/metric keys across the release.
3. Resolve secondary_metric independently per delivery, check window_days and review population, and retain any additional explicit safety gate. Windows span 2–8 days on client rows. A published settled review may lag delivery. Do not infer settlement just by adding window_days. Use the specified attribution and review windows, report text, dates and status. If the required audit is the latest published snapshot, pending supersedes older confirmation (case_189). Report conflicting or incomplete cohorts explicitly.
4. All 62 null outcome counts and 77 null secondary numerators carry settles_on. This is an expected date, never a value. Missing evidence with no usable report is unavailable. Across deliveries 42 lack an outcome-stage row and 59 lack a secondary row including 17 peers. Never infer a confirmed zero from absence. A confirmed zero count is 0 even when the resulting cost per outcome is undefined. A measured zero numerator with positive denominator is 0%. A zero denominator gives null. Keep partial windows separate from full-window decisions.
5. For current ad limits require both reported_on and effective_on by cutoff. Across all limits 116 were published later and 184 effective later, overlapping. Resolve applicable revisions by effective date and publication within the same authorization, reading reason for scope, supersession, signed price, cue, handoff, sample inventory or timing. No duplicate (scope, ad, effective, reported) keys. Keep independent constraints together. Apply the same temporal logic to dated question terms. Never use a future revision as an early clearance.

## Metrics and decisions

Let S be matching historical spend, Q confirmed qualifying units, N the secondary numerator and D its denominator. Aggregate only disjoint compatible settled cohorts. Sum underlying counts and spend once per delivery. Never average rates or costs. Do not combine a partial arm's Q with all its spend. Compare limits by exact cross multiplication before display rounding.

- Cost = S/Q for Q > 0. Confirmed count = Q. Compare Q/S for marginal efficiency when appropriate. Higher clicks, installs or raw volume alone cannot establish value. For a projected block use floor(price × Q/S) where requested, only with positive S. Report historical and projected bases separately.
- Net value = Q × (unit contribution − applicable per-unit incentive) − S. Divide by S for observed net per dollar when requested. 36 scored requests supply $26 or $42 directly, six specify signed ad-level terms in prose and ten supply an incentive with signed contributions in limit reasons. Never subtract credits twice. For these full reservations substitute projected whole Q and booking price, enforce positive net and exclusivity. Missing required economics cannot be assumed zero.
- Secondary percent = 100 × ΣN/ΣD for the exact metric. Use secondary_reports counts, never reconstruct D from Q by default. Check <= or >= inclusively. Headroom in percentage points is limit minus actual for ceilings, reversed for floors. Ten audit requests have another historical metric present. Read the question for additional gates, e.g. case_429 requires zero live-mode misroutes separately.
- Audit floors use approved-poster QR sessions / all audited attributed QR sessions, correct practice organization starts / all audited first starts after installs, qualifying companies' bookings / all audited demo bookings, intended-role PDF deliveries / all audited successful deliveries, or correct assigned-link first attempts / audited merchants attempting checkout. Preserve non-converters where the definition includes them.
- Diagnostic rates use the stated population, e.g. CTR = 100 × clicks/impressions, segment retention = 100 × end/start playbacks, segment CTA per 100 = 100 × cta_clicks/playbacks_at_start. Check denominators, units and period. Segment counts are engagement evidence only.
- Start with the request's available budget B. Worked plans reconcile directly to budget_usd. Historical delivery spend is the performance basis. No general ledger is supplied. Do not subtract historical spend again or pool cases against a shared brief. Reconstruct any expressly stated prior commitments once, checking total and testing allowance. Unallocated = B − sum of current rollout dollars. Use integer cents or exact decimals. No published decimal-place mandate. Prefer cent precision and compact JSON numbers.
- Require campaign ownership, eligible=1, permitted market/audience/channel/device, approved delivered creative, mature support and request-specific minima. Sum all ads within scope cap and all matching placements within applicable ad or shared caps. Null cap means no numeric ceiling supplied, zero blocks. Of 726 eligible scopes, 80 lack caps and 29 have zero. 18 ad limits have capacity, 17 zero and one positive. Respect local units and any explicit conversion or capacity-inclusive quote. No universal USD conversion is given. Escalate uncertain capacity to validation.
- Default to placement-level checks. Explicit portfolio rules override only the specified check. Cases 293 and 442 require combined projected counts, fixed overlapping options and no proration. One adds a local limit. Enumerate feasible subsets for indivisible choices, test slots and overlaps. Simple independent divisible caps need only arithmetic on the model's proposed amounts. For coupled divisible caps or portfolio rates consider linear constraints with a documented yield basis. Withhold unsupported funds, including on pending, failed, unapproved, nonpositive required value or exhausted inventory. Explain what could release them.

## Comparisons and creative evidence

98 comparisons, two arms each, 210 distinct assigned deliveries. Fourteen arms have two deliveries. IDs arm_01 and arm_02 recur across comparisons. All comparison rows are published by the relevant cutoff. A recorded design can still have pending outcomes. No separate completion column exists. Read assignment_method, changed_element and held_fixed for every membership. Cross-check actual delivered copy, CTA, media, dates, audience, placement, offer, destination, spend, randomization, roster overlap and measurement windows. Report both arms, membership, pooled spend/Q and N/D when justified, limits, missing results and implications. Separate observed full-ad differences from isolated causal claims. Verify both copy language and audience preference, including assignment notes. Do not transfer a historical win to an unapproved placement.

For future tests name both arms, one change, controls, comparable assignment, sample per arm, maturity and switching rule covering both metrics. Evaluate stated gates such as settled zero before proposing. Keep proposals outside today's rollout. Cost = both arms' media plus one-time fees once, or use the quoted total once. Compare to rollout residual and applicable allowance. Check deduplicated available users per arm separately from daily throughput. For parallel arms use the slower ceiling(required/daily) duration. Respect authorized start, delivery schedule, review lag and explicit result deadline. Where start is day zero, add full delivery days then full reporting days. Check mutually exclusive slot alternatives (case_433). Explain infeasibility and the needed change. No invented prices or generic deadline substitutions.

### Media

Split nonempty media_path on newlines relative to dataset/. Six ads have 3 or 8 paths. Eight have none. All 88 files resolve, 64 paths recur and 84 unique SHA-256 contents exist. Copy and CTA may be null. Decode inventory verified 60 JPEG images and 28 H.264 MP4s with AAC audio (23 at 48 kHz and five at 44.1 kHz), video streams 6.0–53.933 seconds. Audio stream presence does not establish speech.

Inspect exact copy and CTA for language, offer or instruction changes. Check all relevant carousel panels, crops, visible addresses, products and overlays for placement and peer claims. Decode original-time frames at cuts, early cues, boundaries and within relevant segments. Check playback bounds per delivery even for identical files (case_216). 594 segment records cover 270 deliveries. Three assets have reported ends just beyond decoded video duration. Preserve reported bounds and use actual frame times, without fabricating frames. Inspect synchronized audio for spoken, music or sound-dependent claims and verify mute requirements visually. No explicit transcription requirement was found. For new concepts include actionable scene, copy and CTA with linked performance and creative observations.

In a sample spot check, ad_13 at 5.500 s shows “Pick the time that works for you” above a pickup selector within 4.000–7.800 s. The first CHAGEE tiramisu-teas-1 image for ad_102 shows one tall drink in a tilted white photo border with handwritten callouts. Neither observation alone establishes lift.

## Exact export

```text
case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale
```

Use UTF-8 without BOM and LF per SUBMISSION.md even though the checked-out header ends CRLF. Parse CSV with proper quoting. Require exactly 500 unique scored IDs and eight cells each. case_id and brief rationale are strings, unallocated_budget_usd a nonnegative number. Each JSON cell is a compact single-line array of objects, empty array when unused. Reject duplicate keys, nonfinite numbers, stringified numbers and booleans in numeric positions. Use JSON null for unknown values.

- allocations_json entries require ad_variant_id (ads.ad_id string), scope (object containing scope_id string), allocation_usd (positive number). Reconcile totals and consolidate duplicate placements in the writer before validation.
- decision_metrics_json entries for each decision-relevant ad and placement require ad_variant_id, scope, primary and secondary objects. Both metrics have name string, value number or null, unit string (USD, count, percent) and status string (confirmed, pending, unavailable, partial_window, projected). Secondary adds operator string, limit number and meets_limit boolean or null if indeterminate. Include spend_usd and qualifying_outcomes and underlying numerator/denominator as useful sample-supported audit fields.
- creative_recommendations_json entries use ad_variant_id string or null for unbased new ideas, element and proposed_change strings, reference string for material timestamp, exact line or image detail. Supply original window bounds where relevant. Cite in evidence_refs_json. Some samples also supply reason and source_id.
- comparisons_json entries have status, comparison_id, and arms, varied, held_fixed as lists of strings. For analyzed use recorded comparison and arm IDs and finding string with both results, counts, status and limit checks. For proposed use null comparison_id, short arm names and decision_rule string. When priced include estimated_cost_usd and available_for_test_usd numbers and fits_budget boolean. Include fits_deadline boolean only for a specified result deadline. Include sample sizes and timing when material.
- evidence_refs_json entries have source_id and detail strings. Cite exact case, scope, delivery, outcome-report, secondary-report, ad-limit, ad, ab-test and video-segment IDs as applicable. Preserve underscores and leading zeros. Map claims to real records. For brief claims use campaign ID plus brief path in detail as a project convention.
- Forecasts, bounds, timing and sample sizes are conditional. The guide supplies no universal nested schema, confidence level or rounding rule. Use projected status and explicit units, basis, horizon, counts and assumptions alongside historical results. Label any requested interval with method and endpoints. No explicit uncertainty or confidence interval wording found in scored questions. Validate extensions against the actual request before export.

### Sample checks

All 37 worked IDs matched. All rollout totals balanced, 26 retained funds. Parsed 59 allocations, 270 metric entries (110 secondary passes, 96 failures, 64 pending), seven creative entries, two analyzed and seven proposed comparisons, and 752 citations. Recomputed all 270 metric pairs from same-placement cutoff reports within 0.00501 display tolerance including null checks. This sample check does not validate scored snapshot selection or causal attribution. Only two proposals include cost fields and none demonstrate deadline fields. Use semantic regression and adversarial fixtures beyond exact sample matching.

## Phase 2 verification notes

- Explicit delivery references are only part of peer access. Where there is no named ID, a peer brand and region in the question can identify same-campaign peer records. This adds three visible peer deliveries in a scored request and allows the worked Meesho reference. They remain benchmark-only. Superseded visible records can be cited to explain a discrepancy. The registry verifies existence and access, while the resolution identifies the authoritative record.
- Of 270 worked metric pairs, 269 primary and all 270 secondary selected report IDs appear directly in the worked citations. One primary report is omitted from the citation list. Its calculated value still matches. All 752 supplied citation IDs resolve.
- The 62 unavailable scored primary figures comprise 42 missing outcome reports, 10 confirmed zero outcomes with undefined cost, and 10 ineligible deliveries lacking applicable unit contribution. Preserve zero counts and null costs separately. Six signed unit-value requests abbreviate the second term to an amount followed by the ad ID.
- A signed return correction to a retained-order count preserves that event basis when the assignment audit establishes deduplication. Other conflicting definitions or review windows block automatic pooling. Comparison maturity measures available data only. Publication is the recorded date, with no separate completion date.
- Diagnostic engagement series may encode inclusive calendar windows in measurement_definition. Keep partial dashboard periods distinct. A segment extent is the outer interval of observed segments, without evidence of playback in any gap.

## Release schema appendix

Read-only SQLite inventory. Each database has one table named for its file stem. Column entries show declared type (T text, I integer, R real), distinct non-null values and null rows as distinct/null. A question mark marks declared nullable fields. PK order follows SQLite. No declared foreign keys.

### ab_tests

210 rows. PK (comparison_id, arm_id, delivery_id).

`comparison_id T 98/0` `arm_id T 2/0` `delivery_id T 210/0` `assignment_method T 195/0` `changed_element T 126/0` `held_fixed T 118/0` `reported_on T 66/0`

### ads

221 rows. PK (ad_id).

`ad_id T 221/0` `campaign_id T 30/0` `ad_copy T? 168/3` `cta T? 19/18` `media_path T 81/0` `ad_source T 2/0` `brand T 40/0`

### ad_limits

792 rows. PK (limit_id).

`limit_id T 792/0` `scope_id T 324/0` `ad_id T 94/0` `max_spend_usd R? 76/0` `remaining_capacity I? 2/774` `effective_on T 155/0` `reported_on T 141/0` `reason T 263/0`

### case_scopes

1239 rows. PK (scope_id).

`scope_id T 1239/0` `case_id T? 537/45` `country T 20/0` `region T? 63/0` `audience T 225/0` `platform T 6/0` `channel T 16/0` `device T? 3/0` `os T? 8/0` `language T? 24/2` `age_band T? 20/0` `eligible I? 2/45` `max_spend_usd R? 58/593`

### delivery_report

2155 rows. PK (delivery_id).

`delivery_id T 2155/0` `scope_id T 1236/0` `delivery_date T 344/0` `impressions I 1976/0` `clicks I 1360/0` `interactions I? 1449/0` `video_starts I? 758/1252` `spend_usd R 962/0` `ad_id T 221/0`

### outcome_reports

4571 rows. PK (report_id).

`report_id T 4571/0` `delivery_id T 2155/0` `event T 82/0` `stage T 2/0` `count I? 861/62` `reported_on T 492/0` `settles_on T? 57/4509` `measurement_definition T? 166/4049`

### secondary_reports

2193 rows. PK (report_id).

`report_id T 2193/0` `delivery_id T 2096/0` `metric T 61/0` `numerator I? 117/77` `denominator I? 617/0` `window_days I 7/0` `reported_on T 431/0` `settles_on T? 39/2116`

### video_segment_metrics

594 rows. PK (segment_report_id).

`segment_report_id T 594/0` `delivery_id T 270/0` `segment_start_ms I 79/0` `segment_end_ms I 110/0` `playbacks_at_start I 433/0` `playbacks_at_end I 411/0` `cta_clicks I? 86/0` `reported_on T 60/0`

## Scored metric dictionary

By campaign, with scored request count, required event and brief definition. Read each full brief for attribution and exclusions. Secondary windows in days are observed across matching scored reports, never a substitute for checking the selected cohort.

- **campaign_01** (16) `confirmed_eligible_kit_request` The exercise’s fulfillment log confirms an eligible kit request. Count each request once. `kit_eligibility_rejection_rate` (3).
- **campaign_02** (20) `net_fulfilled_featured_apple_unit` One paid, fulfilled unit of a featured SKU attributed to the campaign. Count units using Target’s order lines and deduct cancellations and returns when the reporting window settles. `late_gift_fulfillment_rate` (3).
- **campaign_03** (16) `first_fulfilled_attributed_app_order` A person clicks the ad, installs the app for the first time within 24 hours, and places their first paid in-app order within 48 hours of that install. The order must be fulfilled at a participating store. These are the exercise’s attribution windows. `seven_day_uninstall_rate` (7).
- **campaign_04** (16) `confirmed_eligible_gift_claim` One eligible participant completes the free-gift flow and receives confirmation that their gift will be sent. Count each confirmed claim once. `approved_poster_share_of_qr_entries` (7), `rejected_eligible_area_claim_rate` (3).
- **campaign_05** (16) `unique_confirmed_intended_guide_download` An eligible person clicks an assigned ad and completes a download of its intended guide within 48 hours. Confirm successful PDF delivery in the exercise’s download log. Count the first qualifying download per person across the campaign. `failed_guide_delivery_rate` (2/3), `intended_audience_share_of_delivered_guides` (7).
- **campaign_06** (16) `four_distinct_lines_active_and_ports_complete` One eligible household activates four distinct lines on the promoted plan within seven days of an attributed ad click. Confirm that all four lines are active and that any required number transfers are complete. Count each household once. `number_transfer_failure_rate` (3/8).
- **campaign_07** (16) `retained_eligible_stack_case_order` Count each paid, fulfilled eligible Stack Leatherette order once after cancellations and returns settle. `eligible_case_return_rate` (7).
- **campaign_08** (16) `first_completed_eligible_trade_in_estimate` Count the first completed estimate in the campaign’s trade-in flow for a supported device and condition. `invalid_estimate_rate` (3).
- **campaign_09** (16) `retained_eligible_fold8_switcher_order` Count one paid, fulfilled order for the featured Fold8 per eligible household after cancellations and returns settle. `eligible_fold8_return_rate` (7).
- **campaign_10** (16) `unique_confirmed_ai_factory_guide_download` Count the first confirmed delivery of the assigned guide after an eligible attributed click. `failed_guide_delivery_rate` (3).
- **campaign_11** (20) `retained_eligible_playset_order` One paid, fulfilled Barnes & Noble order containing an eligible playset after the exercise return window. `late_gift_delivery_rate` (3).
- **campaign_12** (16) `attended_qualified_token_spend_demo` Count one attended demo per qualifying company for the featured workflow. `qualified_demo_no_show_rate` (3/5), `target_company_share_of_booked_demos` (7).
- **campaign_13** (16) `first_confirmed_two_channel_cross_post` One scheduled launch post reaches confirmed publication on both assigned test channels. Count each eligible workspace once. `two_channel_publication_failure_rate` (3).
- **campaign_14** (16) `eligible_attributed_first_app_open` One attributed first app open after an eligible new install. `install_eligibility_rejection_rate` (3).
- **campaign_15** (18) `fulfilled_featured_multipack_order` Count a paid, fulfilled order for the featured pack once. `stock_related_cancellation_rate` (3).
- **campaign_16** (18) `verified_eligible_in_store_purchase` One eligible paid purchase per campaign code confirmed by a synthetic store receipt. `invalid_campaign_code_rate` (3).
- **campaign_17** (16) `attended_eligible_kangoo_e_tech_test_drive` One attended test drive in the featured trim per eligible business. `dealer_no_show_rate` (3/4/6).
- **campaign_18** (16) `fulfilled_eligible_first_grocery_order` One paid, fulfilled first grocery order per eligible customer. `substitution_rate` (3).
- **campaign_19** (18) `first_paid_delivered_eligible_app_order` The first paid, delivered eligible app order after an attributed ad click. `first_order_delivery_failure_rate` (3).
- **campaign_20** (16) `retained_eligible_air_monarch_iv_order` One Air Monarch IV order paid, fulfilled and retained after the exercise return window. `eligible_air_monarch_iv_return_rate` (7).
- **campaign_21** (16) `fulfilled_first_app_order_from_new_install` One paid, fulfilled first order after an attributed new installation. `seven_day_uninstall_rate` (7).
- **campaign_22** (16) `fulfilled_paid_featured_tiramisu_drink_order` One fulfilled paid order for either featured drink, deduplicated by order ID. `paid_pickup_cancellation_rate` (3).
- **campaign_23** (18) `first_completed_assigned_test_mode_checkout` The first completed Stripe test checkout on the Payment Link for the assigned exercise. `first_attempt_assigned_test_link_share` (7), `live_mode_misrouting_rate` (3).
- **campaign_24** (16) `verified_first_published_working_project` One first project published per builder, with the published URL and prescribed workflow verified. `post_publish_verification_failure_rate` (3).
- **campaign_25** (16) `retained_eligible_soundgear_clips_order` One paid, fulfilled order for JBL Soundgear Clips after the exercise return window. `eligible_soundgear_clips_return_rate` (7).
- **campaign_26** (20) `retained_eligible_coastal_collection_order` A paid, fulfilled order for one of the featured Coastal Collection SKUs, with returns accounted for. `coastal_collection_return_rate` (7).
- **campaign_27** (16) `retained_order_with_featured_creme_bar` Count paid, fulfilled orders with at least one featured Creme Bar after returns and substitutions. `featured_bar_substitution_rate` (3).
- **campaign_28** (16) `verified_first_sandbox_campaign_published` One first campaign per eligible organization reaches published status in the sandbox. `first_sandbox_publish_failure_rate` (3).
- **campaign_29** (16) `first_submitted_review_of_passing_agent_change` Count one review per eligible developer when the assigned change passes the exercise tests and the review is submitted. `first_exercise_test_failure_rate` (3).
- **campaign_30** (16) `first_verified_assigned_workflow_after_install` One first completed starter workflow after an attributed new installation, verified against the exercise’s expected output. `correct_practice_org_share_of_workflow_starts` (7), `workflow_verification_failure_rate` (3).
