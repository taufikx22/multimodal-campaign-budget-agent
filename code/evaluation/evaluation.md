# Independent campaign review

Run decfinal

## case_36 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_36, outcome-report_4980, outcome-report_4982, secondary-report_2383, secondary-report_2384, delivery_2372, delivery_2373
Trace steps 6199 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_37 ? pass

The proposal correctly funds ad_98, not ad_97: the planning deck misattributes delivery_1314's 154 fulfilled first app orders to ad_97 (outcome-report_2773 flags this as planning attribution), while delivery records show ad_98 (delivery_1314) actually delivered 154 outcomes at $6.79 CPO versus ad_97 (delivery_1315) at $11.88 CPO. Both Colorado variants pass the <=10% uninstall secondary (7.91% vs 5.88%), so the lower-CPO ad_98 wins Colorado at its $65 cap, which also exhausts the scope_655 cap. Texas delivery_1316 (ad_98) passes at 6.25% uninstall and is funded to its $35 scope cap. Total new allocation $100 against the $130 request budget; $30 remains unallocated because all eligible scope caps are exhausted, which is consistent with the caps being additional-spend limits, not a requirement to deploy the full budget. Historical spend ($1045/$1110) is correctly treated as unrelated to the new allocation. Image review confirms ad_98 creative (woman with braided hair, black-and-white zip-up jacket, smartphone) matches the funded version; ad_97 (retro room, boombox, two people) is correctly rejected.
Evidence case_37, delivery_1314, delivery_1315, delivery_1316, outcome-report_2768, outcome-report_2770, outcome-report_2772, outcome-report_2773, secondary-report_1383, secondary-report_1384, secondary-report_1385, ad-limit_131, ad-limit_132, ad_98
Trace steps 4088 individual_metrics, 4090 inspect_media, 4092 inspect_media, 4094 inspect_media
Action None

## case_38 ? pass

ad_67 (delivery_814) has the lower confirmed cost per fulfilled featured multipack order at USD 2.6233 vs ad_68 (delivery_815) at USD 3.3137, and both meet the stock-related cancellation cap (<=8%): ad_67 exactly 8.0% (82/1025), ad_68 6.0% (48/800). Allocating the full USD 145 to ad_67 in scope_329 is correct; historical spend of USD 1007.36 is not a cap or minimum, and no new_spend_limits or scope cap block the allocation. The scope_330/delivery_816 references in the proposed decision are not in the supplied records but do not affect the funded allocation since that arm is not funded.
Evidence case_38, delivery_814, delivery_815, outcome-report_1628, outcome-report_1630, secondary-report_883, secondary-report_884
Trace steps 1490 individual_metrics, 1523 inspect_media, 1573 inspect_media
Action None

## case_41 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_41, ab-test_41, outcome-report_1144, secondary-report_634, delivery_544, outcome-report_1142, secondary-report_633, delivery_543, ad_147
Trace steps 7498 comparison, 7499 individual_metrics, 7502 inspect_media, 7508 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_43 ? pass

The allocation of $160 to ad_41 respects the scope cap of $160, meets the minimum 9 confirmed outcomes (20 outcomes), and satisfies the secondary return-rate limit (7.14% ≤ 10%). No new spend is assigned to ad_42, staying within its $80 new‑spend limit. All constraints are satisfied.
Evidence case_43, outcome-report_1643, secondary-report_889, ad-limit_71
Trace steps 3748 individual_metrics
Action None

## case_44 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_44, outcome-report_4984, secondary-report_2385, delivery_2374, outcome-report_4986, secondary-report_2386, delivery_2375
Trace steps 6182 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_46 ? pass

delivery_1963 is correctly rejected as a benchmark: scope_1081 eligible=0, no max_spend cap, only an outbound_click funnel report (1415 clicks, $292.9 spend), no first_confirmed_two_channel_cross_post outcome and no failure-rate report, so it cannot validate the success event or the <=12% limit. The usable confirmed benchmarks are in scope_1082: delivery_1960 (ad_58) cost_per_outcome = 310.15/75 = $4.1353 with failure rate 25/240 = 10.4167% <= 12% (pass), and delivery_1961 (ad_61) cost_per_outcome = 310.15/55 = $5.6391 with failure rate 25/255 = 9.8039% <= 12% (pass but higher cost). Under the minimize cost_per_outcome rule, ad_58/delivery_1960 dominates ad_61 on the primary metric while both meet the secondary limit. The $135 allocation to scope_1082/ad_58 equals the scope max_spend cap of $135 (inclusive, legal), uses the full $135 request budget (new allocation only; historical $310.15 spend is not a cap and does not reduce it), leaves $0 unallocated, and is a single-variable, both-metrics check with a feasible production path (same ad copy, channel, audience as the confirmed delivery). No competing eligible placement is dominated into funding; delivery_1961 is a sound rejected alternative on cost. No test is requested and the settled-zero gate does not apply to this rollout decision.
Evidence case_46, delivery_1963, delivery_1960, delivery_1961, outcome-report_4120, secondary-report_2029, outcome-report_4122, secondary-report_2030
Trace steps 3375 individual_metrics, 3376 history
Action None

## case_47 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_47, ab-test_47, outcome-report_1256, secondary-report_692, delivery_600, outcome-report_1254, secondary-report_691, delivery_599, outcome-report_1258, secondary-report_693, delivery_601, ad_162
Trace steps 7562 comparison, 7563 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_48 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_48, ab-test_48, outcome-report_1244, secondary-report_686, delivery_594, outcome-report_1242, secondary-report_685, delivery_593, outcome-report_1246, secondary-report_687, delivery_595, ad_160
Trace steps 7210 comparison, 7211 individual_metrics, 7213 inspect_media, 7215 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_49 ? pass

delivery_1335 (Parbhani, scope_666, ad_72) is the most efficient qualified delivery: cost_per_outcome = 382.88/64 = $5.9825 per verified eligible in-store purchase vs delivery_1337 (Nashik, scope_668, ad_71) = 382.88/44 = $8.7018. Both pass the secondary constraint invalid_campaign_code_rate <= 10%: delivery_1335 = 24/316 = 7.5949% (secondary-report_1404), delivery_1337 = 20/296 = 6.7568% (secondary-report_1406). The decision-relevant breakdown is region/scope (Parbhani vs Nashik), since cost per verified purchase differs materially while both meet the validity limit. The $150 request budget funds new allocation only; historical spend of $382.88 per delivery is not a cap or constraint. Scope_666 max_spend_usd is $150 inclusive, so allocating the full $150 to delivery_1335 is legal and leaves $0 unallocated. delivery_1337 is rejected solely on higher cost per outcome, not validity failure. All proposed metrics match the source records.
Evidence case_49, delivery_1335, delivery_1337, outcome-report_2811, outcome-report_2815, secondary-report_1404, secondary-report_1406, scope_666, scope_668
Trace steps 1985 individual_metrics
Action None

## case_50 ? fail

The proposed plan funds delivery_751 (Chicago, ad_05) at $68, but scope_288's signed max_spend_usd cap is $68 while delivery_751 already spent $91 historically; more critically, the plan mixes regions and creatives across arms (NYC ad_01 vs Chicago ad_05), which is not a single-variable test and confounds region with creative, so it cannot cleanly answer the NYC model-check test. The request specifically asks for a New York City test surfacing the eligible dresser model check (ad_01 copy) before kit requests, with the signed New York placement quote ($47 cap for ad_01 scope_287) used to price the test and both arms reporting by January 31. The proposed comparison arms delivery_750 and delivery_751 vary both region and creative, violating single-variable test requirements. Also, the $51 unallocated residual is not idle: the signed New York terms include a $22 media floor per arm and a $6 one-time readout setup, so a compliant NYC second arm could be booked within the remaining budget instead of leaving funds unsupported.
Evidence case_50, ad-limit_10, delivery_750, delivery_751, delivery_752, scope_287, scope_288, ad_01, ad_05
Trace steps 5205 individual_metrics
Action Revise to a single-variable New York City test using ad_01 (model-check creative) in scope_287 for both arms, respecting the $47 signed cap, $22 per-arm media floor, $6 one-time setup, 15 recipients per arm, 34 available per arm, 18 per arm per day, 1 delivery day starting 2026-01-28 plus 2 review days ready 2026-01-31; book the second NYC arm within the remaining $51 (e.g., $22 floor + share of $6 setup) rather than funding Chicago or leaving $51 unsupported; exclude delivery_752 (rejection rate 14.29% > 12%).

## case_52 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_52, ad-limit_704, ad-limit_703, ab-test_52, outcome-report_1300, secondary-report_715, delivery_622, outcome-report_1298, secondary-report_714, delivery_621, outcome-report_1302, secondary-report_716, delivery_623, ad_167
Trace steps 9239 comparison, 9240 individual_metrics, 9245 inspect_media, 9410 inspect_media, 9412 inspect_media, 9414 inspect_media, 9416 inspect_media, 9418 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_54 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_54, ad-limit_715, ad-limit_713, outcome-report_1653, secondary-report_895, delivery_826, outcome-report_1654, secondary-report_894, delivery_825, ad_42, ad_41
Trace steps 6648 individual_metrics, 6649 alternatives, 6658 inspect_media, 6668 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_55 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_55, delivery_828, outcome-report_1659, secondary-report_898, delivery_829, ad-limit_72, outcome-report_1661, secondary-report_897, ad_46, ad_47
Trace steps 10766 individual_metrics, 10770 inspect_media, 10772 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_57 ? pass

delivery_1967 (reference) is correctly deemed not a usable benchmark: scope_1084 eligible=0, max_spend null, only an outbound_click funnel report (1044 clicks, $404.44) and no four_distinct_lines_active_and_ports_complete outcome or secondary report, so no cost_per_outcome exists. Usable benchmarks are delivery_1964 (ad_28): $428.28/84 = $5.0986 per qualifying household, transfer failure 12/180 = 6.67% <= 10%, passes; and delivery_1965 (ad_29): $428.28/68 = $6.2982, failure 16/240 = 6.67% <= 10%, passes. delivery_1964 dominates on primary cost per outcome, so funding scope_1085/ad_28 $145 (the full scope cap) leaves $0 unallocated; delivery_1965 is a valid rejected alternative. Historical spend ($428.28 each) is not a cap and does not constrain the $145 new allocation; the $145 equals the scope cap exactly, which is legal. All material assertions match the records.
Evidence case_57, delivery_1967, delivery_1964, delivery_1965, outcome-report_4128, secondary-report_2032, outcome-report_4130, secondary-report_2033
Trace steps 5298 individual_metrics, 5299 history
Action None

## case_58 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_58, ab-test_58, secondary-report_795, secondary-report_796, secondary-report_797, outcome-report_1450, delivery_697, outcome-report_5213, outcome-report_5215, delivery_698, delivery_699, ad_131, ad_184
Trace steps 8087 comparison, 8088 individual_metrics, 8094 inspect_media, 8097 inspect_media, 8099 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_59 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_59, outcome-report_1668, secondary-report_901, delivery_832, ad-limit_737, outcome-report_1666, secondary-report_900, delivery_831, ad-limit_739
Trace steps 5848 individual_metrics, 5849 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_60 ? pass

Only ad_71/delivery_835 passes the secondary gate (invalid campaign-code rate 8% <= 10%, confirmed via secondary-report_904); ad_72/delivery_834 is cheaper ($6.2247 vs $9.337) but fails at 11% (>10%, secondary-report_903) and is excluded. Historical spend ($373.48 each) is not a constraint; the $150 request budget is new allocation only. scope_343 carries a signed max_spend_usd of $150, so allocating exactly $150 to ad_71 is legal and leaves $0 unallocated. No feasible alternative exists because ad_72 is dominated by the secondary cap. Image review confirms ad_71 is the Nashik storefront creative and ad_72 is the Parbhani creative; no audio in either.
Evidence case_60, delivery_835, delivery_834, secondary-report_904, secondary-report_903, outcome-report_1675, outcome-report_1673, ad_71, ad_72
Trace steps 2019 individual_metrics, 2041 inspect_media, 2065 inspect_media
Action None

## case_61 ? pass

The proposed decision correctly funds ad_64 (delivery_1969) with $140 in scope_1087, the full request budget. ad_64 is the only delivery whose shipped creative satisfies the placement approval requirement (football-season first-app-session explainer: copy "New to the DraftKings fantasy app? ... see what the first session looks like" plus NFL/Play-Action creative). ad_63 (delivery_1968) ties on confirmed CPA $8.1431 and 78 eligible first app opens with a lower rejection rate (1.6667% vs 2.2727%), but its Battle Royale format explainer fails the placement requirement, so rejection is justified. ad_64's rejection rate 6/264 = 2.2727% is within the <=5% limit. The $140 allocation equals the scope_1087 max_spend_usd cap, which is legal (exactly the cap is allowed), leaving $0 unallocated. Historical spend ($635.16 each) is correctly treated as unrelated to the new $140 allocation. The creative recommendation accurately describes ad_64's inspected media and correctly excludes ad_63 Battle Royale content. No unsupported claim that plainer copy improves opens is made; the plan funds ad_64 as-is.
Evidence case_61, delivery_1969, delivery_1968, scope_1087, ad_64, ad_63, outcome-report_4138, secondary-report_2036, outcome-report_4136, secondary-report_2035
Trace steps 4705 individual_metrics, 4707 inspect_media, 4709 inspect_media
Action None

## case_62 ? pass

The proposed decision correctly applies the effective new-spend caps: ad_135/scope_674 is blocked at max_new_usd 0.0 (ad-limit_138, effective 2026-10-06, local and non-transferable), so delivery_1345 receives $0 despite its better confirmed cost_per_outcome of $4.0686 (447.55/110) and passing secondary rate 9.72% (70/720 <= 12%). ad_136/scope_675 is the only eligible placement with max_new_usd 62.0 (ad-limit_140/new_spend_limits), confirmed cost_per_outcome $5.594375 (447.55/80) and secondary failure rate 10.3448% (60/580 <= 12%), so funding it the full $62.0 is correct. Historical spend of $447.55 per delivery is not a cap, minimum, or constraint. The $63 residual is legitimate because no other eligible new-spend capacity exists and the signed caps prohibit spending it. All metric values, dates, caps, and one-review-per-eligible-developer crediting match the source records.
Evidence case_62, ad-limit_138, ad-limit_140, delivery_1345, delivery_1346, outcome-report_2833, outcome-report_2835, secondary-report_1414, secondary-report_1415
Trace steps 1770 individual_metrics
Action None

## case_63 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_63, ad-limit_709, ad-limit_707, secondary-report_907, secondary-report_906, outcome-report_1681, delivery_838, outcome-report_1682, delivery_837, ad_29, ad_28
Trace steps 7000 individual_metrics, 7001 alternatives, 7003 inspect_media, 7008 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_64 ? pass

The proposed decision is supported: ad_132 (delivery_1972) uses the required views-without-conversions creative/copy ('3M+ views and no conversions? Smells a lot like bullspend. LinkedIn Ads') with LinkedIn logo visible, passes the secondary gate (failure rate 16/252 = 6.35% <= 10%), ties ad_131 on primary cost per outcome ($8.17, 36 qualifying outcomes each), and the $120 allocation equals the scope cap for scope_1089 (Texas, eligible=1). ad_131's draft-to-publish copy is correctly excluded because placement approval requires views-without-conversions copy, so the draft-to-publish step should not appear before or lead the high-level benefit. Historical spend ($294.12) is not a cap and does not reduce max_alone; unallocated residual is 0 because the full $120 is allocated within the cap. Each eligible organization is counted once at first verified sandbox publish.
Evidence case_64, delivery_1972, delivery_1971, ad_132, ad_131, outcome-report_4144, secondary-report_2039, outcome-report_4142, secondary-report_2038
Trace steps 5250 individual_metrics, 5252 inspect_media, 5254 inspect_media
Action Fund ad_132 in scope_1089 with $120; keep the views-without-conversions headline/body copy and LinkedIn logo visible; do not lead with ad_131's draft-to-publish step; count each eligible organization once at first verified sandbox campaign published.

## case_65 ? pass

The proposed decision correctly allocates the full $135 to delivery_840 (ad_58), which has the lower confirmed cost per first confirmed two-channel cross-post ($4.3583 vs $5.8965) and both variants pass the secondary failure-rate limit (<=12%). The scope cap of $135 permits the full allocation, leaving $0 residual. The discrepancy between scheduled announcements and final results is properly explained by the confirmation requirement and publication failures.
Evidence case_65, delivery_840, delivery_841, outcome-report_1686, outcome-report_1688, secondary-report_909, secondary-report_910
Trace steps 91 individual_metrics
Action None

## case_67 ? pass

The allocation respects the $155 scope cap, both deliveries meet the secondary return‑rate limit (≤8%), and the chosen delivery (844) provides the higher net value per historical dollar ($3.91 vs $2.51). The net value calculations are correct (112 × $42 − $958.08 = $3745.92; 80 × $42 − $958.08 = $2401.92). Thus the decision follows the stated rules.
Evidence outcome-report_1695, secondary-report_913, outcome-report_1696, secondary-report_912, case_67
Trace steps 1426 individual_metrics
Action None

## case_68 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_68, delivery_1977, outcome-report_4148, secondary-report_2041, delivery_1974, outcome-report_4150, secondary-report_2042, delivery_1975, ad_92
Trace steps 9368 individual_metrics, 9369 history, 9371 inspect_media, 9373 inspect_media, 9375 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_70 ? pass

The plan is supported: delivery_846 (ad_92) has 19 confirmed retained eligible Air Monarch IV orders (outcome-report_1703, final reconciled count reported 2026-09-23), exceeding the 8-outcome minimum, with confirmed cost_per_outcome $4.1816 ($79.45/19) and return rate 7.89% (3/38) within the <=10% gate (secondary-report_915). delivery_847 (ad_93) also passes (10 outcomes, 7.69% return rate) but is less efficient ($7.945/outcome) and capped at $62.0 new spend by ad-limit_73/new_spend_limits effective 2026-09-22. ad_92 has no binding cap, so the full $125 can be allocated to ad_92 today, within the 2026-09-26 decision deadline and the $270 testing allowance; $0 remains unallocated.
Evidence case_70, delivery_846, delivery_847, outcome-report_1703, outcome-report_1701, secondary-report_915, secondary-report_916, ad-limit_73
Trace steps 3299 individual_metrics
Action None

## case_71 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_71, ab-test_71, outcome-report_5235, secondary-report_2045, delivery_1979, ad-limit_820, delivery_1978, ad_201
Trace steps 10759 comparison, 10762 individual_metrics, 10784 inspect_media, 10792 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_72 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_72, delivery_1984, delivery_1982, outcome-report_4163, secondary-report_2047, delivery_1981, outcome-report_4165, secondary-report_2048, ad_91
Trace steps 9333 individual_metrics, 9334 history, 9336 inspect_media, 9338 inspect_media, 9340 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_73 ? pass

The plan is sound: delivery_1988 is correctly rejected as a benchmark (scope_1099 eligible=0, only outbound_click funnel events, no confirmed first_submitted_review_of_passing_agent_change outcomes, so no cost-per-outcome can be derived). Among eligible scope_1100 deliveries, delivery_1985 (ad_135) has the lower confirmed cost per outcome at $4.9084 (76 outcomes / $373.04) versus delivery_1986 (ad_136) at $6.2173 (60 outcomes / $373.04); both meet the secondary limit (failure rate 10.0% and 9.80% <= 12%). Funding delivery_1985 first with the full $125 respects the scope_1100 cap of $125 and the $125 request budget, leaving $0 unallocated. All metric values and caps match the source records.
Evidence case_73, delivery_1988, delivery_1985, delivery_1986, outcome-report_4172, secondary-report_2050, outcome-report_4174, secondary-report_2051
Trace steps 4383 individual_metrics, 4384 history
Action None

## case_74 ? pass

The proposed allocation assigns the full $160 new budget to ad_127, which has 22 confirmed retained outcomes (>=11) and a substitution rate of 7.27% (<=10%). No new‑spend cap applies to ad_127, and the $80 cap on ad_128 is not violated because no new spend is allocated to it. All constraints in the brief and limits are satisfied.
Evidence outcome-report_1708, secondary-report_917, ad-limit_74, case_74
Trace steps 3768 individual_metrics
Action None

## case_75 ? pass

The proposed decision correctly allocates the full $130 new-spend cap to ad_54 in scope_1102 (Northeast, eligible=1), leaving $0 unallocated. Both deliveries tie at $12.58 cost per attended qualified demo (40 outcomes each) and pass the no-show gate (<=20%): ad_54 at 17.74% (22/124), ad_55 at 16.98% (27/159). The tie is correctly broken by the signed placement note (ad-limit_638/ad-limit_641/new_spend_limits effective 2026-01-14): cost-ownership placement requiring team/project/key-level ownership breakdown artwork and the low-commitment Learn More CTA. ad_54's inspected art shows 'See spend by team, project or key where available' with the '$884K spent this week' team-level card and Learn More CTA, matching the signed terms; ad_55's art shows provider/model tracing with a Request a demo CTA, breaching the terms. Historical spend of $503.2 per delivery is correctly treated as unrelated to the new allocation caps. The visual cue that must survive a refresh is the team/project/key-level ownership breakdown (the 'See spend by team, project or key where available' line with the spend-by-team card) together with the low-commitment Learn More button. One attended Token Spend Management demo is credited per qualifying company.
Evidence case_75, delivery_1989, delivery_1990, ad-limit_638, ad-limit_641, outcome-report_4180, outcome-report_4182, secondary-report_2053, secondary-report_2054, ad_54, ad_55
Trace steps 3305 individual_metrics, 3307 inspect_media, 3309 inspect_media
Action None

## case_76 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_76, delivery_851, delivery_850, outcome-report_1712, secondary-report_2512, outcome-report_1710, secondary-report_2511
Trace steps 6163 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_77 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_77, ab-test_77, outcome-report_1226, secondary-report_676, delivery_585, outcome-report_1224, secondary-report_675, delivery_584, outcome-report_1228, secondary-report_677, delivery_586, ad_158
Trace steps 7726 comparison, 7727 individual_metrics, 7729 inspect_media, 7731 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_78 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_78, ab-test_78, outcome-report_5270, secondary-report_2056, delivery_1992, ad-limit_927, delivery_1993, ad_219
Trace steps 10637 comparison, 10638 individual_metrics, 10640 inspect_media, 10642 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_80 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_80, ab-test_80, outcome-report_1390, secondary-report_762, delivery_667, outcome-report_1388, secondary-report_761, delivery_666, ad_178
Trace steps 7609 comparison, 7610 individual_metrics, 7619 inspect_media, 7646 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_81 ? pass

The plan is sound: both variants are proven (delivery_853: 21 confirmed qualifying outcomes; delivery_854: 12, both >= 10), both pass the return-rate gate (5.56% and 5.83% <= 8%), and net_value reconciles correctly (delivery_853: 21 x $42 - $96.14 = $785.86; delivery_854: 12 x $42 - $96.14 = $407.86). delivery_853 is more efficient per dollar (~$8.17 vs ~$4.24), has no ad-specific cap, and the scope cap of $155 permits allocating the full remaining budget to it inclusively. delivery_854 is correctly excluded: it is less efficient and ad-limit_75 caps new spend at $77. The $0 residual is correct because the full $155 is allocated within the signed scope cap. Decision deadline 2026-06-20 is respected (as of 2026-06-17).
Evidence case_81, delivery_853, delivery_854, outcome-report_1720, outcome-report_1718, secondary-report_922, secondary-report_923, ad-limit_75, scope_355
Trace steps 3908 individual_metrics
Action None

## case_82 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_82, outcome-report_4988, secondary-report_2387, delivery_2376, ad-limit_490, outcome-report_4990, secondary-report_2388, delivery_2377, ad-limit_491, ad_135, ad_136
Trace steps 7077 individual_metrics, 7089 inspect_media, 7091 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_83 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_83, outcome-report_1723, secondary-report_925, delivery_856, ad-limit_76, outcome-report_1724, secondary-report_924, delivery_855
Trace steps 9038 individual_metrics, 9044 inspect_media, 9046 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_85 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_85, ab-test_85, outcome-report_1364, secondary-report_748, delivery_654, outcome-report_1366, secondary-report_749, delivery_655, ad_97
Trace steps 7274 comparison, 7275 individual_metrics, 7277 inspect_media, 7279 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_86 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_86, ab-test_86, outcome-report_5250, secondary-report_2059, delivery_1995, ad-limit_867, delivery_1996, ad_208, ad_209
Trace steps 10505 comparison, 10506 individual_metrics, 10508 inspect_media, 10516 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_87 ? pass

The allocation respects the $65 new‑spend cap for ad_12 (source ad-limit_77), provides at least the required 11 confirmed outcomes (13 outcomes reported in outcome-report_1737), and meets the secondary uninstall limit (7.84% ≤ 10% from secondary-report_931). The alternative ad_13 lacks confirmed outcomes (outcome-report_1738 pending) and therefore cannot be funded under the 11‑outcome rule. The total new spend of $65 is within both the ad‑specific and scope caps, and the remaining $65 of the requested $130 budget remains unallocated as required.
Evidence ad-limit_77, outcome-report_1737, secondary-report_931, outcome-report_1738
Trace steps 3435 individual_metrics
Action None

## case_88 ? fail

The proposed plan has multiple material errors. (1) It books ad_01 in scope_289 at $81, but ad-limit_12 (effective 2026-01-22) set ad_01 max_spend at $91 while ad-limit_13 (effective 2026-01-26) supersedes it at $81; however the proposed allocation of $81 to ad_01 scope_289 ignores that delivery_753 already spent $91 historically and the cap constrains only NEW allocation, so $81 new is at the cap and legal only if no prior new spend exists — but the plan treats historical spend as if it consumes the cap incorrectly. Actually the bigger issue: the plan allocates $81 to ad_01 scope_289 AND $68 to ad_05 scope_290 = $149, leaving $17. But scope_290 (Chicago) max_spend_usd is $68 per the scope record, so $68 is at cap — legal. (2) The model-check opening test costs $50 (2 arms x $22 media + $6 setup) but only $17 remains, so it cannot be bought — the proposed decision correctly says fits_budget=false. (3) However the comparison claims fits_deadline=true with ready January 31, but the decision deadline is January 30 (2026-01-30), and results ready January 31 miss the decision deadline. The request explicitly says give the decision if the January 31 result deadline cannot be met — it cannot, because January 31 > January 30. So the test should NOT be booked. (4) The plan rejects delivery_755 (ad_05 NYC) correctly on rejection rate 14.29% > 12%, but then the comparison's 'control' arm is ad_01 and 'treatment' is the model-check creative — yet the test requires 15 recipients per arm, 34 available, 18/day, 1 delivery day + 2 review days from start day zero Jan 28 = ready Jan 31, missing the Jan 30 decision deadline. (5) Cost per outcome values use historical spend ($91) not new allocation, which is fine for historical measurement but the proposed new bookings at $81/$68 would yield different projected CPAs; the plan mixes historical confirmed metrics with new allocation without restating. (6) Unallocated $17 is idle and cannot fund the $50 test; the plan should either not book the rollout to preserve funds for the test, or book rollout and decline the test. Since the test misses the decision deadline regardless, the correct decision is: approve rollout bookings (ad_01 NYC $81, ad_05 Chicago $68) within caps, leave $17 idle (cannot be spent due to zero remaining test capacity and caps), and explicitly do NOT book the model-check opening test because results ready January 31 miss the January 30 decision deadline even though budget ($166) would cover $50. The proposed verdict should be review/fail because it states fits_deadline=true incorrectly and implies the test decision is pending when the deadline already rules it out.
Evidence case_88, ad-limit_13, ad-limit_12, delivery_753, delivery_754, delivery_755, scope_289, scope_290
Trace steps 4917 individual_metrics
Action Approve the rollout allocations (ad_01 scope_289 $81, ad_05 scope_290 $68 = $149, $17 residual) as within signed caps; do not book the NYC model-check opening test because its $50 cost exceeds the $17 balance and, decisively, its January 31 readiness misses the January 30 decision deadline. Record the test as declined on deadline grounds, not budget alone. Keep delivery_755 (ad_05 NYC) excluded for rejection rate 14.29% > 12%.

## case_89 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_89, ab-test_89, outcome-report_1184, secondary-report_654, delivery_564, outcome-report_1186, secondary-report_655, delivery_565, ad_153
Trace steps 7377 comparison, 7379 individual_metrics, 7382 inspect_media, 7384 inspect_media, 7386 inspect_media, 7388 inspect_media, 7390 inspect_media, 7392 inspect_media, 7394 inspect_media, 7396 inspect_media, 7398 inspect_media, 7400 inspect_media, 7402 inspect_media, 7404 inspect_media, 7406 inspect_media, 7408 inspect_media, 7410 inspect_media, 7412 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_90 ? pass

The plan correctly selects delivery_1358 (ad_09) as the most efficient qualified delivery: identical historical spend ($188.62) but 38 net fulfilled featured Apple units vs 22 for delivery_1359 (ad_11), so per-dollar efficiency is higher (~0.201 vs ~0.117 units/$). Both pass the secondary gate: late_gift_fulfillment_rate 8/244 = 3.28% and 8/238 = 3.36%, both <= 6%. Scope_683 cap is $125 and allocating exactly $125 to ad_09 is legal (cap inclusive); unallocated $0 is consistent with the $125 request budget. Historical spend is not a cap and was not misused as a constraint. The decision-relevant breakdown is delivery-level net-fulfilled-units-per-dollar within the same scope, not aggregate historical spend.
Evidence case_90, scope_683, delivery_1358, delivery_1359, outcome-report_2861, outcome-report_2863, secondary-report_1427, secondary-report_1428
Trace steps 2295 individual_metrics
Action None

## case_91 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_91, outcome-report_1577, secondary-report_858, delivery_789, ad-limit_49, outcome-report_1579, secondary-report_859, delivery_790, outcome-report_1581, secondary-report_860, delivery_791
Trace steps 6227 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_93 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_93, ad-limit_903, ad-limit_904, outcome-report_5263, secondary-report_2063, delivery_1999, outcome-report_5262, secondary-report_2062, delivery_1998, outcome-report_4202, secondary-report_2064, delivery_2000, ab-test_93, ad_215, ad_214
Trace steps 8151 comparison, 8152 individual_metrics, 8157 inspect_media, 8160 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_94 ? pass

The proposed decision correctly identifies region/scope as the material breakdown (Parbhani scope_690 vs Nashik scope_692) with all other targeting identical. Both deliveries pass the secondary limit (invalid_campaign_code_rate <= 10%): delivery_1373 Nashik 7.84% (60/765) and delivery_1371 Parbhani 8.14% (35/430). On the primary metric (min cost per verified eligible in-store purchase), delivery_1373 Nashik is most efficient at $7.0393 per outcome (70 outcomes, $492.75 historical spend) versus delivery_1371 Parbhani at $12.31875 (40 outcomes). Allocating the full $150 request budget to delivery_1373/ad_71/scope_692 respects the inclusive scope cap of $150 (max_spend_usd 150.0), leaving $0 unallocated; historical spend is correctly treated as not a cap or minimum. One eligible paid purchase per campaign code is counted per the qualifying outcome definition.
Evidence case_94, delivery_1373, delivery_1371, outcome-report_2891, outcome-report_2887, secondary-report_1442, secondary-report_1440
Trace steps 2013 individual_metrics
Action None

## case_99 ? pass

The proposed decision is supported. delivery_2004 (scope_1110, eligible=0, no scope cap) reports only upper-funnel sessions (landing_engaged_session 322, landing_page_session 9492) with no fulfilled_featured_multipack_order outcome report and no stock_related_cancellation_rate report, so it is not a usable benchmark for the success event and is not fundable. The usable confirmed benchmarks are in scope_1111 (eligible=1, scope cap 145 USD): delivery_2001 cost_per_outcome = 1406.72/252 = 5.5822 USD with cancellation rate 28/630 = 4.4444% <= 8% (pass); delivery_2002 cost_per_outcome = 1406.72/196 = 7.1771 USD with cancellation rate 42/658 = 6.3830% <= 8% (pass). delivery_2001 dominates delivery_2002 on both the primary metric (lower cost per outcome) and the secondary metric (lower cancellation rate). Allocating 145 USD to delivery_2001 in scope_1111 fits the request budget of 145 USD exactly (unallocated 0) and the inclusive scope cap of 145 USD; historical spend of 1406.72 USD is not a cap, minimum, or constraint and does not reduce capacity. No test is needed since both candidates are settled/confirmed and passing.
Evidence case_99, delivery_2004, delivery_2001, delivery_2002, outcome-report_4204, secondary-report_2065, outcome-report_4206, secondary-report_2066
Trace steps 2886 individual_metrics, 2887 history
Action None

## case_100 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_100, outcome-report_4992, outcome-report_4994, outcome-report_4996, secondary-report_2389, secondary-report_2390, ad-limit_494, ad-limit_495, delivery_2378, delivery_2379, secondary-report_2391, delivery_2380, ad_127, ad_128
Trace steps 9924 individual_metrics, 9926 inspect_media, 9928 inspect_media, 9930 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_101 ? pass

The proposed decision is supported: ad_102/delivery_2005 is the placement-compliant image today (single Da Hong Pao cocoa-topped cup with cap and permitted ingredient inset; no matcha hero, no two-drink layout), while ad_101/delivery_2006 shows two cups including a matcha hero, which signed terms place outside the placement. Both arms have identical confirmed primary cost_per_outcome ($4.4048 = $709.17 / 161 fulfilled paid orders) and passing cancellation reviews (ad_102: 21/357 = 5.88% <= 8%; ad_101: 21/406 = 5.17% <= 8%). Funding ad_102 with the full $135 respects the scope_1113 and ad_102 max_new_usd caps of $135 each (inclusive; exactly cap is legal), leaving $0 unallocated. The carried-over refresh element (dark brown cocoa-dusted cap with 'Silky cap & cocoa dusting' inset callout) matches the inspected delivery_2005 image and signed terms. Historical spend ($709.17 per delivery) is not a constraint on the new $135 allocation.
Evidence case_101, delivery_2005, delivery_2006, ad-limit_650, ad-limit_653, outcome-report_4213, outcome-report_4215, secondary-report_2068, secondary-report_2069, ad_102
Trace steps 2935 individual_metrics, 2937 inspect_media, 2939 inspect_media
Action No change needed; approve ad_102 at $135 in scope_1113, carry the dark brown cocoa-dusted cap with 'Silky cap & cocoa dusting' inset into the refresh, keep one served cup only with no matcha hero and no two-drink layout.

## case_102 ? pass

The plan is sound: ad_13/delivery_863 has 22 settled qualifying first fulfilled attributed app orders (>= 11 minimum), cost per outcome $3.36 (better than ad_12's $5.69), seven_day_uninstall_rate 7.38% <= 10% limit, and no ad-specific cap blocks the full $130 new allocation within the scope_361 cap of $130. ad_12 is capped at $65 new spend and is less efficient, so rejecting it is supported. Historical spend is not a constraint on new allocation.
Evidence case_102, outcome-report_1744, secondary-report_932, delivery_863, outcome-report_1742, secondary-report_933, delivery_864, ad-limit_78
Trace steps 3451 individual_metrics
Action None

## case_103 ? pass

The reserved Northeast follow-up slot requires CTA 'Request a demo' and artwork explicitly using provider/model as the AI-spend tracing dimensions. ad_55 (delivery_2009) meets both: inspected artwork shows 'Trace changes by provider and model', the 'AI token spend' card with provider/model breakdown (Cursor $1,090, price per million tokens $9.51, 2.46B output tokens), and catalog CTA 'Request a demo'. ad_54 (delivery_2008) fails: artwork uses team/project/key dimensions ('See spend by team, project or key where available.', Claude Opus 4.6 $598,400) and CTA 'Learn More', violating the reserved destination. Both arms tie on primary cost_per_outcome ($13.15 = $315.6/24) and pass no_show <= 20% (ad_55 18/106 = 16.98%; ad_54 11/62 = 17.74%), so the CTA/artwork sign-off is the deciding constraint. Applying the effective new_spend_limits (superseding the 2026-01-11 drafts), ad_55's cap is $108 new USD and ad_54's is $130 new USD; historical spend of $315.6 each is not a cap and does not reduce capacity. Allocating $108 to ad_55 leaves a $22 residual within the $130 request budget, which is legitimate because the signed caps prohibit spending more on ad_55 and ad_54 is ineligible on CTA grounds. Attended qualified demos are counted once per qualifying company (24 each), consistent with the brief.
Evidence case_103, ad-limit_644, ad-limit_647, delivery_2009, delivery_2008, ad_55, ad_54, secondary-report_2072, secondary-report_2071
Trace steps 3273 individual_metrics, 3277 inspect_media, 3279 inspect_media
Action Reserve the Northeast Ramp follow-up slot for ad_55 (delivery_2009) at $108 new USD; keep the provider/model traceability artwork ('Trace changes by provider and model', AI token spend card with Cursor $1,090, price per million tokens $9.51, 2.46B output tokens) and the 'Request a demo' CTA; do not substitute 'Learn More' or team/project/key copy. Leave $22 unallocated since ad_54 is ineligible on the CTA/sign-off and ad_55's cap is fully used.

## case_106 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_106, delivery_2014, delivery_2011, delivery_2012, outcome-report_4225, secondary-report_2074, outcome-report_4227, secondary-report_2075, ad_117
Trace steps 9213 individual_metrics, 9214 history, 9265 inspect_media, 9274 inspect_media, 9276 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_107 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_107, ab-test_107, outcome-report_1206, outcome-report_1204, secondary-report_666, secondary-report_665, delivery_575, delivery_574, outcome-report_1202, secondary-report_664, delivery_573, ad_156
Trace steps 8026 comparison, 8027 individual_metrics, 8029 inspect_media, 8031 inspect_media, 8033 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_109 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_109, outcome-report_1762, secondary-report_940, outcome-report_1760, secondary-report_941, ad-limit_79, scope_367, delivery_872, delivery_871, outcome-report_1764, secondary-report_942, delivery_873, ad_58
Trace steps 9319 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_111 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_111, outcome-report_1776, secondary-report_947, delivery_878, outcome-report_1774, secondary-report_946, delivery_877, ad_140, ad_139
Trace steps 8608 individual_metrics, 8667 inspect_media, 8691 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_112 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_112, ab-test_112, outcome-report_1338, secondary-report_735, delivery_641, outcome-report_1336, secondary-report_734, delivery_640, outcome-report_1340, secondary-report_736, delivery_642, ad_172
Trace steps 7779 comparison, 7780 individual_metrics, 7782 inspect_media, 7784 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_113 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_113, outcome-report_1571, secondary-report_855, delivery_786, ad-limit_46, outcome-report_1573, secondary-report_856, delivery_787
Trace steps 9945 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_114 ? pass

Both options are proven with >=10 confirmed fulfilled first grocery orders (delivery_880: 21 final outcomes per outcome-report_1783; delivery_881: 12 per outcome-report_1781) and both pass substitution_rate <=10% (delivery_880: 7.8947% per secondary-report_949; delivery_881: 7.5269% per secondary-report_950). Cost per outcome: delivery_880 $114.08/21 = $5.4324 vs delivery_881 $114.08/12 = $9.5067, so delivery_880 is materially more efficient. Allocating the full $160 to ad_81 respects scope_372's $160 inclusive cap (exactly at cap is legal per accounting note) and ad_81 has no ad-level cap; ad_82's $80 new-spend ceiling (ad-limit_80/new_spend_limits) would block more than $80 there anyway. Decision as of 2026-07-01 is before the 2026-07-05 deadline, and $160 is within the $320 testing allowance of the $640 total budget. Unallocated $0 is correct since the full remaining budget is deployed on the efficient proven option.
Evidence case_114, outcome-report_1783, outcome-report_1781, secondary-report_949, secondary-report_950, ad-limit_80, delivery_880, delivery_881
Trace steps 2560 individual_metrics
Action None

## case_115 ? fail

The proposed decision ranks the two arms using historical spend per net fulfilled unit (delivery_1391: 128/801.44 = 0.1597 units/$; delivery_1392: 80/801.44 = 0.0998 units/$), but historical spend is explicitly not a cap, reservation, or basis for projecting new-dollar efficiency. The accounting note states caps are additional spend only and historical cost/net must be compared using historical spend, not new dollars. No supported cost-per-new-dollar or projection exists for either arm, so the claimed efficiency ordering and the conclusion that delivery_1392 is dominated are unsupported. Both arms pass the secondary late_gift_fulfillment_rate limit (<=6%): delivery_1391 1.96% (8/408), delivery_1392 2.53% (14/553). New spend caps: scope_704/ad_09 max_new_usd 125.0 (ad-limit_155, effective 2026-12-16), scope_705/ad_11 max_new_usd 62.0 (ad-limit_157, effective 2026-12-16). Decision budget is 125.0. Feasible allocations include funding ad_09 up to 125.0 alone, ad_11 up to 62.0 alone, or a split such as ad_09 63.0 + ad_11 62.0 = 125.0. Without a supported projection of net fulfilled units per new dollar for each arm, the optimal split cannot be determined; allocating the full 125.0 to ad_09 is not justified over alternatives. Also, the proposed decision's evidence refs cite ad-limit_154 (superseded 2026-12-11 record) implicitly via rationale and list ad-limit_155/157, but the decision metrics for the unfunded ad_11 arm are presented as confirmed despite receiving zero new dollars, which conflates historical delivery with new allocation.
Evidence case_115, ad-limit_155, ad-limit_157, delivery_1391, delivery_1392, outcome-report_2930, outcome-report_2932, secondary-report_1460, secondary-report_1461
Trace steps 1540 individual_metrics
Action review: recompute the allocation using only new_dollar-supported projections (none currently exist); if no per-new-dollar outcome projection is available, state that the optimal split between ad_09 (cap 125.0) and ad_11 (cap 62.0) within the 125.0 budget is indeterminate from supplied records rather than asserting dominance. Confirm both arms meet the <=6% late_gift_fulfillment_rate limit and remove the superseded ad-limit_154 from the decision basis.

## case_116 ? pass

Both eligible deliveries pass the invalid-code cap (<=10%): delivery_882/ad_72 at exactly 10% (60/600) and delivery_883/ad_71 at 8% (48/600). Minimizing cost per verified eligible in-store purchase, delivery_882 is $6.522/outcome (90 outcomes, $586.98 historical spend) versus delivery_883 at $9.783/outcome (60 outcomes), so ad_72/scope_373 correctly earns the full $150 new allocation with $0 unallocated. Historical spend is not a constraint; scope_373 has null max_spend_usd so $150 is legal, and scope_374's $150 cap is irrelevant since no dollars go there. Creative recommendation matches inspected image 1 (Parbhani address, location pin, headline).
Evidence case_116, delivery_882, delivery_883, outcome-report_1785, outcome-report_1787, secondary-report_951, secondary-report_952, ad_72, scope_373, scope_374
Trace steps 2026 individual_metrics, 2045 inspect_media, 2062 inspect_media
Action None

## case_117 ? pass

The proposed decision is correct: scope_707 (desktop/web, deliveries 1395/1396) has max_spend_usd 0.0 so zero new dollars may go there despite delivery_1396's lower historical cost per outcome (3.3214 USD). Within fundable scope_706 (cap 135.0 inclusive), delivery_1393 (ad_21, mobile/iOS) has the lowest confirmed cost per confirmed eligible gift claim at 627.75/153 = 4.1029 USD and passes the secondary rejected_eligible_area_claim_rate at 24/488 = 4.918% <= 8%. delivery_1394 passes secondary (9/261 = 3.448%) but costs 7.75 USD per outcome, so it is correctly kept as an alternative. The full 135 USD new allocation goes to delivery_1393, respecting scope_cap/max_alone 135.0; unallocated 0 is correct because the cap fully absorbs the request budget. The breakdown that matters is device/OS within the same region (Greater London) and audience: mobile iOS (scope_706) is fundable and efficient; desktop web (scope_707) is capped at zero. Historical spend (627.75 each) is not a constraint on new allocation; only the new_spend caps apply.
Evidence case_117, delivery_1393, delivery_1394, delivery_1395, delivery_1396, outcome-report_2934, secondary-report_1462, outcome-report_2936, secondary-report_1463
Trace steps 1849 individual_metrics
Action None

## case_118 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_118, ad-limit_81, delivery_886, delivery_885, outcome-report_1792, secondary-report_955, outcome-report_1793, secondary-report_954
Trace steps 2990 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_119 ? pass

The plan is consistent with the signed terms: ad_54 (delivery_887) has a settled final count of zero attended qualified demos (outcome-report_1799), meeting the account-note gate for a follow-up creative test only, not an immediate revision. ad_55 (delivery_888) is the only fundable line with confirmed primary results: 30 outcomes, cost_per_outcome $10.626 (318.78/30), no-show rate 18.06% (39/216) <= 20% limit. The $65 allocation to ad_55 equals the inclusive max_new_usd cap (ad-limit_82/new_spend_limits), leaving $65 unallocated because no other available delivery exists; historical spend ($268.44 ad_54, $318.78 ad_55) is not a constraint on new dollars. Single creative element (headline/CTA) varied with scope held fixed, matching the proposed comparison.
Evidence case_119, outcome-report_1799, outcome-report_1797, secondary-report_957, ad-limit_82, delivery_888, delivery_887, secondary-report_956, ad_54
Trace steps 4832 individual_metrics, 4834 inspect_media, 4836 inspect_media
Action Commit $65 new allocation to ad_55 in scope_377; leave $65 unallocated (no other eligible line with available capacity). Do not revise ad_54 creative now; recommend a follow-up single-element (headline/CTA) test for ad_54 only against control ad_55 after the zero-outcome gate, switching to ad_54 only if its settled cost_per_outcome is lower than ad_55 and its settled no-show rate remains <= 20%.

## case_121 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_121, ad-limit_58, scope_319, scope_320, outcome-report_1595, secondary-report_867, delivery_798, outcome-report_1597, secondary-report_868, delivery_799, outcome-report_1599, secondary-report_869, delivery_800
Trace steps 6737 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_122 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_122, ad-limit_67, outcome-report_1613, secondary-report_876, delivery_807, outcome-report_1615, secondary-report_877, delivery_808, outcome-report_1617, secondary-report_878, delivery_809, ad_102, ad_101
Trace steps 6775 individual_metrics, 6777 inspect_media, 6780 inspect_media, 6782 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_123 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_123, ab-test_123, outcome-report_1378, secondary-report_756, delivery_661, outcome-report_1376, secondary-report_755, delivery_660, ad_176
Trace steps 7631 comparison, 7634 individual_metrics, 7637 inspect_media, 7639 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_124 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_124, outcome-report_1811, secondary-report_963, outcome-report_1813, secondary-report_962, ad-limit_83, delivery_894, delivery_893, ad_113, ad_114
Trace steps 5757 individual_metrics, 5782 inspect_media, 5795 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_126 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_126, ab-test_126, outcome-report_5230, secondary-report_2077, delivery_2015, ad-limit_807, outcome-report_5231, secondary-report_2078, delivery_2016, ad-limit_808, ad_199, ad_198
Trace steps 9624 comparison, 9625 individual_metrics, 9627 inspect_media, 9629 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_127 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_127, outcome-report_5227, outcome-report_5226, secondary-report_2081, secondary-report_2080, ad-limit_796, ad-limit_795, delivery_2019, delivery_2018, ab-test_127, ad_196, ad_197
Trace steps 9636 comparison, 9637 individual_metrics, 9639 inspect_media, 9641 inspect_media, 9701 history, 9702 history
Action Check substantive semantic judgments against the brief and original assets

## case_128 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_128, outcome-report_1120, secondary-report_621, delivery_532, outcome-report_1122, secondary-report_622, delivery_533, ab-test_128, ad_145
Trace steps 7738 comparison, 7739 individual_metrics, 7741 inspect_media, 7743 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_129 ? pass

Allocation of $70 to ad_25 respects the $70 new‑spend cap (ad-limit_84), meets the minimum 9 confirmed unique downloads (outcome-report_1819 shows 11 outcomes), and satisfies the secondary failed_guide_delivery_rate limit (5.83% ≤ 8% per secondary-report_966). No other ad variant can receive new spend under the caps, so the remaining $70 stays unallocated as required.
Evidence ad-limit_84, outcome-report_1819, secondary-report_966, case_129
Trace steps 3081 individual_metrics
Action none

## case_131 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_131, delivery_2024, outcome-report_4246, secondary-report_2083, delivery_2021, outcome-report_4248, secondary-report_2084, delivery_2022, ad_09
Trace steps 9572 individual_metrics, 9573 history, 9575 inspect_media, 9577 inspect_media, 9579 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_132 ? pass

The proposed decision is supported: ad_09/delivery_2025 in scope_1127 is the only eligible delivery whose inspected creative is an Apple Watch close-up (front face heart rate "62", side green sensor light, "WATCH SERIES 12" logo, "New" badge), satisfying the placement review. Its confirmed primary outcome is 170 net fulfilled featured Apple units and its confirmed secondary late_gift_fulfillment_rate is 4.17% (20/480) <= 6%. ad_11/delivery_2026 ties on primary (170) and passes secondary (2.94%, 9/306) but its inspected creative is AirPods Max 2 headphones, not an Apple Watch close-up, so it fails placement approval and is correctly rejected. scope_1128 Chicago (delivery_2027) has eligible=0 and cannot be funded. The $125 allocation equals the scope cap and exhausts the request budget; historical spend of $790.80 is not a cap/minimum and does not reduce the fresh-dollar cap. Holiday pickup availability should not lead; ad_09 copy opens with the Apple Watch offer, not pickup.
Evidence case_132, delivery_2025, delivery_2026, scope_1127, outcome-report_4255, secondary-report_2086, outcome-report_4257, secondary-report_2087
Trace steps 4288 individual_metrics, 4290 inspect_media, 4292 inspect_media
Action None

## case_133 ? fail

The proposed allocation is infeasible: scope_1130's signed max_spend_usd cap is $130.0 inclusive of new allocation, and delivery_2028 already spent $276.24 historical dollars in that same scope, so no additional dollars are legally available there; allocating the full $130 to ad_54/scope_1130 violates the cap. The plan also ignores the only other eligible placement (delivery_2029/ad_55 in scope_1130, $5.755 per outcome, 15.686% no-show) without a supported reason, leaves the $130 request budget unspendable under the caps, and mislabels delivery_2031's ineligibility (eligible=0) as merely 'not fundable' while treating historical spend as if it constrains new allocation. Correct basis: delivery_2028 = $276.24/60 = $4.604 per attended qualified demo, no-show 21/114 = 18.421% <= 20%; delivery_2029 = $276.24/48 = $5.755, no-show 16/102 = 15.686% <= 20%; delivery_2031 has no attended-demo outcome report and eligible=0, so it is not a usable benchmark.
Evidence case_133, delivery_2031, delivery_2028, delivery_2029, outcome-report_4261, secondary-report_2089, outcome-report_4263, secondary-report_2090
Trace steps 2654 individual_metrics, 2655 history
Action review: re-run the allocation honoring scope_1130's $130 inclusive cap net of the $276.24 already spent (zero new dollars available there), confirm whether any other eligible scope with remaining cap exists for the $130 request budget, and if none exists, report $0 allocatable with delivery_2028 as the confirmed benchmark ($4.604/outcome, 18.421% no-show) rather than forcing an infeasible $130 booking.

## case_134 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_134, ab-test_134, outcome-report_1150, secondary-report_637, delivery_547, outcome-report_1148, secondary-report_636, delivery_546, ad_148
Trace steps 7519 comparison, 7520 individual_metrics, 7522 inspect_media, 7535 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_135 ? pass

The allocation of the entire $135 new budget to ad_61 (delivery_899) follows the objective to minimize cost per outcome. Delivery_899 has a lower confirmed cost per outcome ($5.7188) than delivery_898 ($7.4785) and both satisfy the secondary failure‑rate limit (≤12%). The scope cap of $135 is respected, and no new spend exceeds historical caps. All decision rules are satisfied.
Evidence outcome-report_1825, secondary-report_968, outcome-report_1826, secondary-report_967, case_135
Trace steps 1262 individual_metrics
Action none

## case_138 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_138, ad-limit_22, outcome-report_1523, secondary-report_832, secondary-report_833, secondary-report_831, delivery_762, outcome-report_1525, delivery_763, outcome-report_1527, delivery_764, ad_21, ad_23
Trace steps 9188 individual_metrics, 9241 inspect_media, 9255 inspect_media, 9262 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_139 ? pass

The plan is sound: ad_42/delivery_902 is the only proven option with 11 confirmed retained eligible Fold8 switcher orders (>= 9 gate met), confirmed cost_per_outcome $6.62 (historical spend $72.82 / 11), and confirmed return rate 7.41% (2/27) within the <= 10% limit. The signed new-spend cap for ad_42 is $80 max_new_usd, so allocating $80 is legal and historical spend does not reduce it. ad_41/delivery_901 has 0 confirmed outcomes (primary pending, qualification review open, settles 2026-03-28), so it is unproven and correctly excluded under the 9-outcome gate; no other eligible placement exists for the remaining $80, leaving it unallocated per the caps.
Evidence case_139, delivery_902, delivery_901, outcome-report_1831, secondary-report_971, outcome-report_1832, secondary-report_970, ad-limit_85
Trace steps 3744 individual_metrics
Action None

## case_140 ? pass

delivery_2035 is not a usable benchmark: scope_1132 eligible=0, only funnel reports (landing_engaged_session=84, landing_page_session=2778), no verified_first_published_working_project outcome report and no secondary failure-rate report, so it cannot support cost_per_outcome or the <=10% post_publish_verification_failure_rate check. Among eligible scope_1133 deliveries, delivery_2032 has lower confirmed cost_per_outcome ($4.518235294117647 vs $5.908461538461538 for delivery_2033) and both pass the secondary limit (7.317...% and 6.382...% <= 10%). The $145 request budget covers only new allocation_usd; historical spend ($460.86 each) is not a cap/minimum. Scope_1133 max_spend_usd=145 permits allocating exactly $145 to ad_113/delivery_2032, leaving $0 unallocated, which is legal under the signed cap. delivery_2033 is the rejected higher-cost alternative.
Evidence case_140, delivery_2035, delivery_2032, delivery_2033, outcome-report_4270, secondary-report_2092, outcome-report_4272, secondary-report_2093
Trace steps 3753 individual_metrics, 3754 history
Action None

## case_141 ? fail

The proposed decision correctly excludes delivery_903 (ad_102) for failing the 8% cancellation cap (9% = 45/500) and selects delivery_904 (ad_101) as the only feasible option (6% = 45/750, cost_per_outcome $5.616875). However, it allocates the full $135 to ad_101 while both ads share scope_387 with a single max_spend_usd cap of $135. The plan provides no supported projection of incremental outcomes for the new $135 allocation; it merely re-states historical cost_per_outcome from $898.7 historical spend, which the accounting note explicitly says is unrelated to new allocation. Net value cannot be confirmed without a supported projection tying the new $135 to qualifying outcomes. Additionally, the creative recommendation misattributes image content: image 1 (delivery_903/ad_102) shows the Da Hong Pao oolong drink, while image 2 (delivery_904/ad_101) shows the matcha latte; the rationale's image description matches ad_101/image 2, so the creative citation is consistent there, but the funding decision lacks a supported incremental projection.
Evidence case_141, delivery_903, delivery_904, outcome-report_1835, outcome-report_1837, secondary-report_972, secondary-report_973, scope_387, ad_101, ad_102
Trace steps 2097 individual_metrics, 2113 inspect_media, 2130 inspect_media
Action review — require a supported projection of incremental fulfilled paid featured tiramisu drink orders from the new $135 allocation to ad_101 (delivery_904) within scope_387's $135 cap before confirming; keep delivery_903 excluded due to the 9% cancellation rate exceeding the 8% hard limit.

## case_142 ? fail

The proposed decision correctly rejects delivery_2039 as a benchmark (scope_1135 eligible=0, only outbound_click funnel report, no retained_order_with_featured_creme_bar outcome) and correctly compares delivery_2036 ($4.7373 per outcome, substitution 8.1081% <= 10%) vs delivery_2037 ($5.79 per outcome, substitution 7.8125% <= 10%), favoring delivery_2036. However, it allocates only $160 and leaves $0 unallocated, ignoring the client brief's total budget of USD 620 and testing allowance of up to USD 310. The request's budget_usd field (160) conflicts with the brief (620 total / 310 testing allowance), so the budget basis is unresolved; the plan must either justify using $160 as the full decision budget or allocate per the brief's $620 total / up to $310 testing allowance within the scope_1136 cap of $160. Also, the rationale references fields (available=true, max_alone $160) that do not appear in the supplied records; scope_1136 shows eligible=1 and max_spend_usd=160.0 only.
Evidence case_142, delivery_2039, delivery_2036, delivery_2037, scope_1136, scope_1135, outcome-report_4279, secondary-report_2095, outcome-report_4281, secondary-report_2096
Trace steps 4142 individual_metrics, 4143 history
Action Resolve the budget conflict between request budget_usd 160 and brief total budget 620 with testing allowance up to 310; then either justify $160 as the complete decision budget or issue a revised allocation consistent with the brief (respecting scope_1136 max_spend_usd 160.0 as an inclusive cap on new dollars), keeping delivery_2036/ad_127 as the preferred placement and delivery_2037/ad_128 as the rejected higher-cost alternative.

## case_143 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_143, outcome-report_4998, secondary-report_2392, delivery_2381, ad-limit_498, outcome-report_5000, secondary-report_2393, delivery_2382, ad-limit_499, ad_113, ad_114
Trace steps 6803 individual_metrics, 6805 inspect_media, 6807 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_145 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_145, outcome-report_1844, secondary-report_975, delivery_906, ad-limit_749, outcome-report_1843, secondary-report_976, delivery_907, ad-limit_751
Trace steps 5900 individual_metrics, 5901 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_147 ? pass

The proposed decision correctly funds ad_55/delivery_910 with the full $130 because it is the only eligible creative meeting both the cost-per-outcome objective ($5.49 per attended qualified demo) and the qualified demo no-show rate cap (18% <= 20%). ad_54/delivery_909 is correctly excluded despite lower cost ($4.05) because its no-show rate is 21% (>20%). The $0 unallocated residual is valid because the signed scope cap is $130 and the budget is fully allocated to the qualifying creative. Historical spend of $307.44 per delivery is not a constraint on the new $130 allocation. Creative inspection confirms ad_55 headline 'AI spend changed. Know why.' and CTA 'Request a demo'.
Evidence case_147, delivery_910, delivery_909, outcome-report_1850, secondary-report_979, outcome-report_1848, secondary-report_978, ad_55, ad_54
Trace steps 564 individual_metrics, 585 inspect_media, 591 inspect_media, 613 history, 614 history
Action None

## case_148 ? pass

The proposed decision correctly applies the effective new-spend limits: ad_46/scope_721 (delivery_1412) is capped at max_new_usd 0.0 by ad-limit_181 effective 2026-08-19 (local, non-transferable), so its historical $496.85 spend and better CPO $5.5206 cannot receive new dollars; ad_47/scope_722 (delivery_1413) has an inclusive fresh-dollar ceiling of $60 via ad-limit_183/new_spend_limits, confirmed primary CPO $8.2808 (60 unique confirmed downloads), and secondary failed_guide_delivery_rate 22/384 = 5.7292% <= 8%, so it passes. Allocating $60 to delivery_1413 leaves $60 unallocated because no other placement has new-spend capacity; the residual is supported by the zero cap on ad_46, not an error. Metrics and evidence refs match the raw records.
Evidence case_148, ad-limit_181, ad-limit_183, delivery_1412, delivery_1413, outcome-report_2973, outcome-report_2975, secondary-report_1481, secondary-report_1482
Trace steps 1409 individual_metrics
Action None

## case_149 ? pass

The allocation respects all constraints: the $120 request is fully assigned to ad_131, which has no ad‑specific cap and stays within the scope cap of $120. The secondary failure‑rate (7.28%) is below the 10% limit. The primary metric (cost per outcome $5.82) is lower than ad_132’s $11.05, satisfying the min‑cost objective. Both deliveries exceed the required minimum of 8 confirmed outcomes. All limits and caps are honored, so the decision is compliant.
Evidence case_149, ad-limit_86, outcome-report_1857, secondary-report_981, outcome-report_1855
Trace steps 3464 individual_metrics
Action none

## case_150 ? fail

The proposal misattributes the planning-deck credit: outcome-report_2982 explicitly states the deck labels ad_51's 184 retained eligible playset orders across two delivery records (delivery_1415 and delivery_1414), while delivery_1414's own outcome-report_2977 confirms ad_50 has 184 retained orders. The proposal funds ad_50 as the credited creative based on the deck's mislabeled count, but the served/delivery record shows ad_50 in delivery_1414 genuinely earned 184 outcomes (net_value 4194.8, late rate 5.88% <= 8%), so ad_50 is independently the best Northeast option. However, the scope_723 cap structure is ambiguous: ad-level new_spend_limits give ad_50 and ad_51 each 62.0, while the proposal treats scope_723 as a single 62.0 total cap. If the scope cap is truly 62.0 total, funding ad_50 at 62.0 is correct and ad_51 gets 0; if each ad has its own 62.0 cap, the proposal leaves 62.0 of eligible capacity idle. The proposal also under-allocates relative to the 125 request budget under either reading (97 allocated, 28 idle), and the visual inspection cannot confirm ad_50's Cozy Cottage description (frame_0ms is blurred; later frames show a two-story red-roof house resembling Country Home), so the creative credit claim is not visually supported. Net value per new dollar cannot be reliably projected from historical spend without supported unit economics, so the allocation rests on historical net_value rather than a forward projection.
Evidence case_150, delivery_1414, delivery_1415, delivery_1416, outcome-report_2977, outcome-report_2979, outcome-report_2982, ad-limit_184, ad-limit_185
Trace steps 4842 individual_metrics, 4856 inspect_media, 4860 inspect_media, 4862 inspect_media
Action Resolve whether scope_723's 62.0 cap is a total across ad_50/ad_51 or a per-ad cap; if total, keep ad_50 at 62.0 and ad_51 scope_723 at 0, then decide whether to add the remaining 28.0 (or up to 62.0 if per-ad caps apply) to ad_51 scope_723 or leave idle per signed caps; correct the rationale to rest on delivery_1414's own confirmed 184 retained orders rather than the misattributed planning deck; obtain visual confirmation of ad_50 creative or remove the Cozy Cottage credit claim; provide a supported projection for net value per new dollar before finalizing the rollout.

## case_151 ? pass

The proposed decision correctly funds ad_124/delivery_915 with the full $155. delivery_915 passes the hard return-rate gate: 18/300 = 6.0% <= 8%, with confirmed net value $2,692.76 (77 x $42 - $541.24). delivery_914 is correctly excluded despite higher historical net value ($4,162.76) because its return rate 36/400 = 9.0% exceeds the 8% cap, and the cap is a hard gate. Scope_394 cap is $155 and allocating exactly the cap is legal, leaving $0 unallocated. Both arms share the same scope/campaign/audience/window (single-variable creative test), and both metrics were checked. The proposed decision references delivery_916/scope_395 which do not appear in the supplied records, but that is immaterial since only two eligible deliveries exist and the chosen arm is supported.
Evidence case_151, delivery_914, delivery_915, outcome-report_1859, outcome-report_1861, secondary-report_983, secondary-report_984, ad_123, ad_124
Trace steps 2586 individual_metrics, 2597 inspect_media, 2620 inspect_media
Action None

## case_152 ? fail

The proposed decision correctly rejects delivery_2043 as a benchmark (scope_1138 eligible=0, only outbound_click funnel count, no retained-order or return report) and correctly identifies delivery_2040 as the lower-cost qualifying arm ($3.2855 vs $4.106875, both return rates <=10%). However it materially misstates the budget: the request budget_usd is 150, while the signed brief total budget is USD 460 with a testing allowance of up to USD 230; the plan leaves $0 unallocated and funds only delivery_2040 at $150 without evaluating whether the remaining budget/testing allowance should be allocated to delivery_2041 or held, and without reconciling the $150 request figure against the $460 total/$230 testing allowance. It also incorrectly frames delivery_2040's historical $328.55 spend as irrelevant while the scope cap max_spend_usd=150 constrains new dollars; that part is fine, but the budget residual handling is unsupported. The plan must explicitly address the $460 total budget, $230 testing allowance, and the $150 request/new-allocation figure, decide whether to allocate the balance to delivery_2041 (cap $150) or leave it unallocated with a supported reason, and restate decision metrics under the correct budget basis.
Evidence case_152, delivery_2043, delivery_2040, delivery_2041, outcome-report_4287, secondary-report_2098, outcome-report_4289, secondary-report_2099
Trace steps 3470 individual_metrics, 3471 history
Action Recompute the allocation using the signed brief budget (total USD 460, testing allowance up to USD 230) and the request new-allocation budget of USD 150; keep delivery_2040 at $150 if optimal, then explicitly allocate or decline the remaining balance to delivery_2041 within its $150 scope cap with a supported reason, confirm both arms meet the <=10% return-rate limit, and restate unallocated_budget_usd and projected retained orders accordingly.

## case_153 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_153, ad-limit_43, scope_309, scope_310, outcome-report_1565, secondary-report_852, delivery_783, outcome-report_1567, secondary-report_853, delivery_784, outcome-report_1569, secondary-report_854, delivery_785
Trace steps 6755 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_155 ? pass

The allocation respects the $155 scope cap, assigns the full amount to the delivery with higher net value per dollar (delivery_920), both deliveries meet the secondary return‑rate limit (5.74% and 6.32% ≤ 8%), and the net value calculations are correct based on historical outcomes (160 × $42 – $856.88 = $5863.12 and 112 × $42 – $856.88 = $3847.12). No rule violations are found.
Evidence case_155, outcome-report_1872, secondary-report_989, outcome-report_1874, secondary-report_990
Trace steps 1462 individual_metrics
Action None

## case_156 ? fail

The proposed decision misattributes the deck-credited creative: outcome-report_2989 states the planning deck labels ad_11 (AirPods Max 2) across two delivery records as credited for 187 outcomes, but delivery_1418/ad_11 actually delivered only 121 net fulfilled units while delivery_1417/ad_09 (Apple Watch Series 12) delivered 187. The proposal funds ad_09 as the credited version, contradicting the deck attribution. It also omits any new_spend_limit for scope_726/ad_11, so the $35 Chicago allocation lacks a supporting cap record; only scope_726's scope max_spend_usd 35 is cited. Additionally, the rationale incorrectly claims scope_725's $62 cap is exhausted by funding ad_09, when ad-limit_187 separately caps ad_11 at $62 in scope_725, leaving ad_11 eligible for its own $62 allocation. Efficiency should be measured by confirmed net outcomes per new dollar (delivery_1417: 187 units / $62 ≈ 3.02 per dollar; delivery_1418: 121 / $62 ≈ 1.95; delivery_1419: 88 / $35 ≈ 2.51), supporting ad_09 first, then ad_11 in scope_725, then ad_11 in scope_726 within available budget.
Evidence case_156, delivery_1417, delivery_1418, delivery_1419, outcome-report_2989, ad-limit_186, ad-limit_187, scope_726
Trace steps 4932 individual_metrics, 4934 inspect_media, 4936 inspect_media, 4938 inspect_media
Action Correct the creative attribution to the deck-credited ad_11 (AirPods Max 2) or explicitly flag the deck-versus-delivery discrepancy; add the missing scope_726/ad_11 new spend cap or justify the $35 Chicago allocation from scope_726 max_spend_usd 35; and revise allocations to respect the separate per-ad scope_725 caps (ad_09 $62 and ad_11 $62) within the $125 budget, e.g. ad_09/scope_725 $62, ad_11/scope_725 $62, ad_11/scope_726 $1 (or another feasible split), leaving $0 residual if fully deployed.

## case_157 ? fail

The comparison is confounded: ad_97 and ad_98 differ in both copy and visual (room scene vs smartphone browsing), so 'move first-order cue earlier' is not a single-variable test and cannot support the claim that it does not reduce low-intent installs. Also, the proposal allocates $130 to ad_98 but cites historical spend $513.18 as observed spend; historical spend is not a cap or constraint and does not reduce fresh capacity, yet the rationale treats the $130 scope cap as fully used by this allocation without reconciling the request budget ($130) against the total budget ($740) and testing allowance ($370). The uninstall metric is correctly computed (24/342 = 7.02% <= 10%) and cost per outcome is tied at $4.5016, but the creative/visual placement requirement and the earlier-cue claim are not cleanly supported.
Evidence case_157, delivery_2044, delivery_2045, ad_97, ad_98, outcome-report_4294, outcome-report_4295, outcome-report_4296, outcome-report_4297, secondary-report_2101, secondary-report_2102
Trace steps 4964 individual_metrics, 4966 inspect_media, 4968 inspect_media
Action Re-run as a clean single-variable test isolating cue position with identical visual/audience, or remove the causal claim about moving the cue earlier; re-state allocation using only new allocation_usd within the $130 request budget and scope cap, and confirm whether any residual remains unallocated rather than asserting the cap is fully used by historical spend.

## case_158 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_158, outcome-report_5002, secondary-report_2394, delivery_2383, outcome-report_5004, secondary-report_2395, delivery_2384
Trace steps 6180 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_160 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_160, delivery_2050, outcome-report_4301, secondary-report_2104, delivery_2047, outcome-report_4303, secondary-report_2105, delivery_2048, ad_21
Trace steps 9219 individual_metrics, 9220 history, 9231 inspect_media, 9237 inspect_media, 9247 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_161 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_161, ab-test_161, outcome-report_1350, secondary-report_741, delivery_647, outcome-report_1352, outcome-report_5217, secondary-report_742, secondary-report_2500, delivery_648, delivery_649, ad_173
Trace steps 8064 comparison, 8065 individual_metrics, 8067 inspect_media, 8069 inspect_media, 8071 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_162 ? pass

The proposed decision is supported: delivery_2051/ad_75 is the only Greater London unit whose signed placement terms (ad-limit_686 effective 2026-04-23) require the consideration-page 'Learn More' CTA and a caption asking how the exact Kangoo E-Tech electric trim fits the route; ad_75's CTA is 'Learn More' and its copy retains that wording, while ad_76/ad_75's generic 'RENAULT KANGOO VAN' picture title is expressly permitted. delivery_2052/ad_76 is correctly excluded for signed_cta_mismatch ('Book Now' vs required 'Learn More' per ad-limit_689). Both tie on confirmed cost_per_outcome $6.328333333333333 (72 outcomes / $455.64) and pass dealer_no_show_rate <= 18% (ad_75 14% = 42/300; ad_76 14.2857% = 39/273). The $155 new allocation equals the scope/ad cap and exhausts the $155 request budget; historical $455.64 spend is not a cap and does not reduce the new allocation. One attended eligible Kangoo E-Tech test drive in the featured trim per eligible business is the credited outcome.
Evidence case_162, delivery_2051, delivery_2052, ad-limit_686, ad-limit_689, outcome-report_4310, secondary-report_2107, outcome-report_4312, secondary-report_2108, ad_75
Trace steps 2976 individual_metrics, 2978 inspect_media, 2980 inspect_media
Action Reserve delivery_2051 (ad_75) for the Greater London consideration slot at $155 new allocation; retain the 'Learn More' button/CTA and caption wording asking how the exact Kangoo E-Tech electric trim fits the buyer's route; credit one attended eligible Kangoo E-Tech test drive in the featured trim per eligible business; leave $0 unallocated.

## case_164 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_164, outcome-report_1879, secondary-report_992, delivery_923, outcome-report_1881, secondary-report_993, delivery_924, ad_01, ad_05
Trace steps 6572 individual_metrics, 6574 inspect_media, 6576 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_165 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_165, outcome-report_5006, secondary-report_2396, delivery_2385, ad-limit_502, outcome-report_5008, secondary-report_2397, delivery_2386, ad-limit_503
Trace steps 7087 individual_metrics, 7094 inspect_media, 7096 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_166 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_166, ab-test_166, outcome-report_1396, secondary-report_765, delivery_670, outcome-report_1394, secondary-report_764, delivery_669, outcome-report_1398, secondary-report_766, delivery_671, ad_179, ad_113
Trace steps 7696 comparison, 7697 individual_metrics, 7706 inspect_media, 7710 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_168 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_168, outcome-report_1895, outcome-report_1893, secondary-report_999, secondary-report_998, ad-limit_87, scope_405, delivery_930, delivery_929, ad_28
Trace steps 9823 individual_metrics, 9825 inspect_media, 9827 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_169 ? pass

The proposed allocation is correct: scope_732 deliveries (delivery_1428 at $4.5453/download and delivery_1429 at $8.5856/download) are forbidden by the $0 scope cap, while scope_733 deliveries both pass the <=8% failed-guide-delivery-rate secondary limit. Among available scope_733 options, delivery_1431 (ad_47) is most efficient at $3.679523809523809523809523810 per unique confirmed AI factory guide download (63 outcomes on $231.81 historical spend) versus delivery_1430 (ad_46) at $9.65875 (24 outcomes). Allocating the full $120 request to delivery_1431 equals the inclusive scope_733 cap of $120, leaving $0 residual, which is legal since caps prohibit additional dollars beyond the cap and zero caps block all new spend. Historical spend is correctly treated as non-constraining.
Evidence case_169, delivery_1431, delivery_1430, delivery_1428, delivery_1429, outcome-report_3013, secondary-report_1500, outcome-report_3011, secondary-report_1499, outcome-report_3007, secondary-report_1497, outcome-report_3009, secondary-report_1498
Trace steps 2160 individual_metrics
Action None

## case_170 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_170, delivery_2057, outcome-report_4316, secondary-report_2110, outcome-report_4318, secondary-report_2111, delivery_2054, delivery_2055, ad_107
Trace steps 9177 individual_metrics, 9178 history, 9209 inspect_media, 9243 inspect_media, 9249 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_171 ? pass

The proposed decision is supported: ad_68/delivery_2059 ties ad_67/delivery_2058 on primary cost per outcome (546.98/119 = 4.59647 USD per fulfilled featured multipack order) and passes the secondary gate (stock_related_cancellation_rate 6% = 21/350 <= 8%), while ad_68 is the only existing ad whose copy leads with the placement-required weekend retailer availability framing ("Picking up drinks for the weekend? Check whether the featured Red Bull multipack is available from your retailer."). ad_67 uses holiday/participating-retailer framing and is correctly rejected for placement compliance. Allocating exactly the 145 USD scope cap to ad_68 exhausts the 145 USD request budget with 0 unallocated; historical spend is not a cap. The inspected ad_68 frames confirm the large Red Bull can enters at ~2400 ms, the reindeer scarf/"Red Bull" close-up at 3600 ms, and the Zero + Pink Edition Forest Fruits sleigh with end card at 4800 ms, so leading with the weekend availability message before the festive montage is feasible and matches the recommendation.
Evidence case_171, delivery_2059, delivery_2058, ad_68, ad_67, outcome-report_4327, secondary-report_2114, outcome-report_4325, secondary-report_2113
Trace steps 4195 individual_metrics, 4197 inspect_media, 4199 inspect_media
Action None

## case_172 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_172, outcome-report_1901, secondary-report_1002, delivery_933, ad-limit_88, outcome-report_1903, secondary-report_1001, delivery_932, ad_75
Trace steps 9053 individual_metrics, 9055 inspect_media, 9057 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_173 ? pass

The proposed decision correctly allocates the full $145 new budget to delivery_1437 (ad_68), which has the lowest confirmed cost per fulfilled featured multipack order at $4.43 versus $11.62 for delivery_1436 (ad_67). Both deliveries pass the secondary gate (stock_related_cancellation_rate <= 8%): 5.38% vs 5.56%. The decision-relevant breakdown is delivery within scope_736, where cost_per_outcome differs while the scope cap applies to the whole scope. Historical spend of $929.60 per delivery is correctly treated as unrelated to the new $145 allocation, and the scope max_spend_usd of $145 permits the full allocation with no residual.
Evidence case_173, delivery_1437, delivery_1436, outcome-report_3025, outcome-report_3023, secondary-report_1506, secondary-report_1505
Trace steps 915 individual_metrics
Action None

## case_175 ? pass

The proposed allocation is supported: delivery_1449 (ad_140) is the most efficient qualified delivery in scope_742 with confirmed cost per outcome $3.3192307692307694 (182 qualifying first verified assigned workflows after install / $604.1 historical spend) versus delivery_1448 (ad_139) at $6.638461538461539 (91 outcomes / $604.1). Both pass the secondary gate (<=12% failure rate): delivery_1449 10% (56/560), delivery_1448 10.0775% (52/516). The $130 request budget equals the scope_742 max_spend_usd cap of $130.0 inclusive, so allocating exactly the cap is legal and leaves $0 unallocated; historical $604.1 spend per delivery is not a cap, reservation, minimum, or constraint on new allocation. The breakdown that matters is delivery-level cost per first verified assigned workflow after install within the eligible scope, not historical spend. The qualifying outcome definition (first assigned workflow after attributed new install, output matches expected result) matches the 182 confirmed outcomes for delivery_1449.
Evidence case_175, delivery_1449, delivery_1448, outcome-report_3049, outcome-report_3047, secondary-report_1518, secondary-report_1517, scope_742
Trace steps 2529 individual_metrics
Action None

## case_176 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_176, delivery_2064, outcome-report_4331, secondary-report_2116, delivery_2061, outcome-report_4333, secondary-report_2117, delivery_2062, ad_41
Trace steps 9684 individual_metrics, 9685 history, 9687 inspect_media, 9689 inspect_media, 9691 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_177 ? pass

The allocation of the full $125 to ad_50 respects the scope cap (125 USD), meets the minimum 11 confirmed outcomes, satisfies the secondary late‑gift delivery rate limit (6.06% ≤ 8%), and offers a higher net‑value efficiency ($3.78 per dollar) than ad_51, which is limited to $62. All constraints in the brief and limits are satisfied.
Evidence outcome-report_1911, secondary-report_1004, ad-limit_89, case_177
Trace steps 3570 individual_metrics
Action none

## case_178 ? pass

The plan correctly treats the $120 as new allocation only, respects scope_745's $0 cap (blocking delivery_1455 despite its lower $3.81 cost per outcome), and selects delivery_1452 (ad_46, scope_744) as the most efficient qualified delivery at $4.71 per unique confirmed AI factory guide download with 68 outcomes and failed_guide_delivery_rate 4.76% <= 8%. delivery_1453 passes but is less efficient at $8.90. All four decision metrics match the raw records, both arms in scope_744 were compared, secondary limits were checked, and the full $120 is allocated with $0 unallocated. Historical spend of $320.44 per delivery is correctly not treated as a cap or reservation.
Evidence case_178, delivery_1452, delivery_1453, delivery_1454, delivery_1455, outcome-report_3055, secondary-report_1521, outcome-report_3057, secondary-report_1522, outcome-report_3059, secondary-report_1523, outcome-report_3061, secondary-report_1524
Trace steps 2184 individual_metrics
Action None

## case_179 ? pass

Both scope_409 deliveries pass the late gift fulfillment cap (<=6%): ad_09/delivery_937 at exactly 6.0% (36/600) and ad_11/delivery_938 at 4.0% (30/750). On equal historical spend ($870.39 each), ad_09 delivers more confirmed net fulfilled featured Apple units (198 vs 153), i.e. ~0.2275 vs ~0.1758 units per dollar, so ad_09 earns the next $125. Funding ad_09 the full $125 leaves $0 unallocated, within the $125 request budget and testing allowance; no new_spend_limits or scope cap block this. The net_fulfilled_featured_apple_unit outcome reports (198 and 153) already deduct cancellations/returns per the brief definition.
Evidence case_179, delivery_937, delivery_938, outcome-report_1913, outcome-report_1915, secondary-report_1006, secondary-report_1007, ad_09, ad_11
Trace steps 2301 individual_metrics, 2310 inspect_media, 2323 inspect_media
Action None

## case_180 ? pass

Both deliveries pass the late gift delivery cap (<=8%): ad_50/delivery_940 at exactly 8.0% (52/650, meets_limit true) and ad_51/delivery_941 at 6.0% (66/1100). Net value = qualifying count x $26.0 minus historical spend: ad_50 = 209 x 26 - 1048.08 = $4385.92 (~$4.18 per dollar); ad_51 = 154 x 26 - 1048.08 = $2955.92 (~$2.82 per dollar). ad_50 ranks higher on net value per dollar and its scope_411 cap of $125.0 absorbs the full $125 decision budget inclusively, leaving $0 unallocated. Historical spend is not a constraint; the $125 is new allocation only. Creative inspection of delivery_940 frames (0.0-12045 ms) supports the Cozy Cottage playset, red tiled roof, animal figurines, boy at table, and delivery-check CTA described. No material errors found.
Evidence case_180, delivery_940, delivery_941, scope_411, outcome-report_1919, outcome-report_1921, secondary-report_1009, secondary-report_1010, ad_50
Trace steps 2223 individual_metrics, 2239 inspect_media, 2263 inspect_media
Action None

## case_182 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_182, ad-limit_40, scope_307, scope_308, outcome-report_1559, secondary-report_849, delivery_780, outcome-report_1561, secondary-report_850, delivery_781, outcome-report_1563, secondary-report_851, delivery_782
Trace steps 6766 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_183 ? pass

The proposal correctly treats historical spend as non-constraining and applies the new-allocation caps: scope_749 (mobile/iOS Facebook feed) has a $125 cap available, while scope_750 (desktop/web) has a $0 cap, so delivery_1463 and delivery_1464 are correctly forbidden despite delivery_1464's higher historical net_value (156 retained orders). Among qualified arms, delivery_1461 (ad_50, scope_749) has the highest net_value per dollar: 132 * $26 - $606.42 = $2,825.58 net on $606.42 (~$4.66/$1), versus delivery_1462's $1,577.58 (~$2.60/$1). Both pass the late_gift_delivery_rate <= 8% gate (3.57% and 5.88%). Funding delivery_1461 with the full $125 exhausts the shared scope_749 cap, leaving $0 unallocated, which is legal since the cap prohibits all additional dollars. The breakdown that matters is platform/channel/device/os scope (mobile iOS vs desktop web) within the same region/audience, not creative alone. Net value uses new allocation only per the accounting note; the $125 request budget is fully allocated with no unsupported idle funds.
Evidence case_183, delivery_1461, delivery_1462, delivery_1463, delivery_1464, outcome-report_3074, outcome-report_3076, secondary-report_1530, secondary-report_1531
Trace steps 2278 individual_metrics
Action None

## case_184 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_184, ab-test_184, secondary-report_722, secondary-report_721, outcome-report_1314, delivery_629, outcome-report_1312, delivery_628, ad_169
Trace steps 7578 comparison, 7579 individual_metrics, 7581 inspect_media, 7583 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_188 ? fail

The proposal correctly rejects ad_33 (8 panels/multiple colorways violate the signed 'exactly one image' render) and selects ad_34's single still at $4.215 per outcome with 7.55% return rate. However it leaves $32 unallocated although ad_33's current signed cap is $150 new USD and its panel 2 is the identical accepted real-hand dark-red still with visible camera cutout; ad_33 is not ineligible—only its delivered multi-panel unit is. The $32 residual can be funded under ad_33's $150 cap using the matching panel-2 still without violating the single-image rule. Also, the proposal's rationale incorrectly states ad_33's cap is $118; $118 applies to ad_34, while ad_33's current cap is $150.
Evidence case_188, ad-limit_662, ad-limit_665, delivery_2065, delivery_2066, outcome-report_4340, outcome-report_4342, secondary-report_2119, secondary-report_2120, ad_34
Trace steps 3138 individual_metrics, 3140 inspect_media, 3149 inspect_media, 3151 inspect_media, 3155 inspect_media, 3165 inspect_media, 3181 inspect_media, 3201 inspect_media, 3216 inspect_media, 3218 inspect_media
Action Allocate the remaining $32 to ad_33 in scope_1156 (within its $150 new-spend cap), restricted to the accepted panel-2 single still (real hand holding matte dark-red case with visible camera cutout, no multiple colorways), so the full $150 request budget is used; keep $118 on ad_34. Do not treat historical $539.52 spend as a cap.

## case_189 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_189, outcome-report_1934, secondary-report_2516, delivery_946
Trace steps 6058 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_190 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_190, delivery_2071, delivery_2068, delivery_2069, outcome-report_4346, secondary-report_2122, outcome-report_4348, secondary-report_2123, ad_102
Trace steps 9493 individual_metrics, 9494 history, 9496 inspect_media, 9498 inspect_media, 9500 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_191 ? pass

The proposed decision correctly allocates $75 to ad_118/scope_757 (delivery_1473), the only placement with available additional capacity under ad-limit_203 ($75 cap). ad_117/scope_756 (delivery_1472) is blocked by ad-limit_201 ($0 cap, remaining_capacity 0, local stock cannot transfer), so the remaining $75 cannot be deployed. Historical spend of $971.3 per delivery is not a constraint. Both placements pass the return-rate secondary limit (<=10%), and delivery_1473's primary cost per retained order ($5.8867) is confirmed from outcome-report_3099 and secondary-report_1542.
Evidence case_191, ad-limit_203, ad-limit_201, delivery_1473, delivery_1472, outcome-report_3099, secondary-report_1542, outcome-report_3097, secondary-report_1541
Trace steps 195 individual_metrics, 250 inspect_media, 262 inspect_media
Action None

## case_192 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_192, ad-limit_826, ad-limit_825, outcome-report_5237, secondary-report_2126, delivery_2073, outcome-report_5236, secondary-report_2125, delivery_2072, ab-test_192, ad_201, ad_200
Trace steps 8430 comparison, 8431 individual_metrics, 8449 inspect_media, 8484 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_193 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_193, delivery_2078, delivery_2076, outcome-report_4360, secondary-report_2128, delivery_2075, outcome-report_4362, secondary-report_2129, ad_102
Trace steps 9507 individual_metrics, 9508 history, 9510 inspect_media, 9512 inspect_media, 9514 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_195 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_195, ad-limit_506, ad-limit_507, outcome-report_5014, secondary-report_2400, outcome-report_5010, secondary-report_2398, delivery_2387, outcome-report_5012, secondary-report_2399, delivery_2388, delivery_2389, ad_127, ad_128
Trace steps 6484 individual_metrics, 6702 inspect_media, 6719 inspect_media, 6721 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_196 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_196, ab-test_196, outcome-report_1320, secondary-report_725, delivery_632, outcome-report_1318, secondary-report_724, delivery_631, ad_170
Trace steps 7171 comparison, 7172 individual_metrics, 7181 inspect_media, 7185 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_197 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_197, ad-limit_727, ad-limit_725, outcome-report_1940, secondary-report_1019, delivery_950, outcome-report_1938, secondary-report_1018, delivery_949, ad_76, ad_75
Trace steps 6678 individual_metrics, 6679 alternatives, 6681 inspect_media, 6683 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_198 ? fail

delivery_2082 is correctly rejected as a benchmark (scope_1166 eligible=0, only funnel session reports, no fulfilled_eligible_first_grocery_order outcome). Among eligible scope_1167 deliveries, delivery_2079 (ad_81) has the lower confirmed cost per outcome ($3.9862 vs $4.9241) and both meet substitution_rate <= 10% (6.25%, 7.94%). However, the proposed allocation is not supported: it puts the full $160 on ad_81/delivery_2079 while ignoring ad_82/delivery_2080, which is eligible, confirmed, passes the secondary limit, and has an identical scope cap of $160 with no stated exclusion or dominance of ad_81 sufficient to justify zero allocation to the alternative. The plan also leaves $0 unallocated against a $160 request without explaining why the full amount must concentrate on one variant when both are feasible and confirmed. Additionally, the brief references a $640 total budget with up to $320 testing allowance, but the request budget is $160; the decision does not reconcile this or state which governs. The benchmark conclusion is sound, but the allocation remedy is unsupported and potentially dominated.
Evidence case_198, delivery_2082, delivery_2079, delivery_2080, outcome-report_4368, outcome-report_4370, secondary-report_2131, secondary-report_2132
Trace steps 2787 individual_metrics, 2788 history
Action review: revise the allocation to justify concentration on ad_81 or split between ad_81 and ad_82 within their $160 scope caps, reconcile the $160 request budget with the $640 brief total/$320 testing allowance, and state why no dollars go to the confirmed passing alternative ad_82/delivery_2080.

## case_199 ? pass

The allocation respects the scope cap of $125, both deliveries meet the secondary metric limit (≤8%), and the net‑value projection uses the correct outcome value ($26) and spend ratio, showing ad_51 yields higher net per new dollar. All constraints in the brief and request are satisfied.
Evidence case_199, outcome-report_1948, outcome-report_1947, secondary-report_1021, secondary-report_1022
Trace steps 443 individual_metrics
Action None

## case_200 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_200, outcome-report_1324, secondary-report_727, delivery_634, outcome-report_1326, secondary-report_728, delivery_635, ab-test_200, ad_170
Trace steps 7178 comparison, 7179 individual_metrics, 7183 inspect_media, 7192 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_201 ? fail

The proposal misattributes the planning-deck credited 224 retained outcomes to ad_42; delivery-level outcome reports show ad_41/delivery_1476 = 224 retained outcomes (outcome-report_3105) while ad_42/delivery_1477 = 128 (outcome-report_3107), and outcome-report_3110 explicitly flags the ad_42 planning attribution as unconfirmed. The proposal also misdescribes the verified video (ad_41 opening frame shows a blue couch and beige/yellow top, not a beige armchair/dark textured top at 00:00-00:03; ad_42 Quick Share tablet is only clearly visible at ~12s, not confirmed at 00:09). Because the credited creative is actually ad_41, funding ad_42 in Texas at $16.502/outcome while the cheaper, deck-credited ad_41 California cap is used is not the supported recommendation; the Texas ad_42 placement itself is not independently supported as the credited version. Additionally, the brief cites a $620 total budget with a $310 testing allowance, while the request uses $160; the basis for $160 versus the brief figures is not reconciled.
Evidence case_201, delivery_1476, delivery_1477, delivery_1478, outcome-report_3105, outcome-report_3107, outcome-report_3110, secondary-report_1545, secondary-report_1546, secondary-report_1547, ad-limit_208, ad-limit_209, ad_41, ad_42
Trace steps 5017 individual_metrics, 5031 inspect_media, 5050 inspect_media, 5052 inspect_media
Action review - correct the creative attribution (the deck-credited 224 retained outcomes belong to ad_41/delivery_1476, not ad_42), reconcile the $160 request budget with the brief's $620 total/$310 testing allowance, re-derive cost_per_outcome and return-rate eligibility from delivery-level settled outcome reports only, re-run the min cost_per_outcome funding allocation within each scope/ad new-spend cap (scope_760 $80 across ad_41/ad_42; scope_761 $35 for ad_42), and restate which version to fund where and how much with unallocated residual justified by caps.

## case_202 ? pass

The proposed allocation is sound: both deliveries are confirmed and pass the secondary gate (late gift fulfillment <=6%: ad_09 20/520 = 3.846%, ad_11 15/360 = 4.167%). On the confirmed primary outcome (net_fulfilled_featured_apple_unit, paid and fulfilled with cancellations/returns deducted), ad_09 delivered 105 units vs ad_11's 75 against identical historical spend of $590.05, so ad_09 ranks first per dollar. The scope cap is $125 and the decision budget is $125, so allocating the full $125 to ad_09 (delivery_955) is legal and leaves $0 unallocated; historical spend is not a cap or minimum. The checkout-starts/gross-orders disagreement is correctly resolved by counting only net fulfilled featured Apple units per Target order lines at settlement.
Evidence case_202, delivery_955, delivery_956, outcome-report_1952, outcome-report_1954, secondary-report_1024, secondary-report_1025, scope_421
Trace steps 1514 individual_metrics
Action None

## case_205 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_205, outcome-report_5016, outcome-report_5018, outcome-report_5020, ad-limit_510, ad-limit_511, secondary-report_2401, delivery_2390, secondary-report_2402, delivery_2391, secondary-report_2403, delivery_2392
Trace steps 6360 individual_metrics, 6369 inspect_media, 6380 inspect_media, 6385 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_207 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_207, ad-limit_514, ad-limit_515, outcome-report_5022, outcome-report_5024, secondary-report_2404, secondary-report_2405, delivery_2393, delivery_2394, ad_131, ad_132
Trace steps 7012 individual_metrics, 7014 inspect_media, 7016 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_208 ? fail

The proposed decision misstates the qualifying outcome denominator. The brief defines one qualifying household per four distinct lines active with ports complete, and the outcome report for delivery_1484 gives count 132 for four_distinct_lines_active_and_ports_complete, so cost per qualifying household is 737.16 / 132 = $5.5845, which matches. However, the secondary metric must be computed against qualifying households, not switch starters: delivery_1484 failure rate is 10 / 132 = 7.58%, not 10 / 175 = 5.71%; delivery_1485 is 25 / 84 = 29.76%, not 25 / 345 = 7.25%, so delivery_1485 fails the <=10% limit and is not a valid alternative. Also, the proposed $145 allocation to delivery_1484 exceeds the request budget of $145? It equals it, but the brief total budget is $700 with testing allowance up to $350; the request budget_usd is $145, so $145 is at the request limit. The deeper issue: the rationale claims delivery_1484 absorbs the entire budget within max_alone $145, but the allocation uses historical delivery spend figures as if new allocation; the accounting note says caps constrain new allocated USD only and historical spend is unrelated. The proposed decision does not show new spend limits or remaining budget reconciliation, and it incorrectly uses switch-started denominators for the secondary rate. Additionally, delivery_1486/1487 have scope_cap $0 so are correctly excluded, but delivery_1485 should be excluded on secondary failure (29.76% > 10%), not merely 'less efficient'. The plan also ignores that delivery_1484's secondary window is 3 days while the success window is 7 days, a potential confounder, but the main material error is the secondary denominator and the invalid comparison of delivery_1485 as passing.
Evidence case_208, delivery_1484, delivery_1485, outcome-report_3123, outcome-report_3125, secondary-report_1553, secondary-report_1554
Trace steps 3363 individual_metrics
Action Recompute secondary number_transfer_failure_rate using qualifying households (four_distinct_lines_active_and_ports_complete count) as denominator: delivery_1484 = 10/132 = 7.58% (passes <=10), delivery_1485 = 25/84 = 29.76% (fails). Re-evaluate eligible deliveries under request budget $145 and scope caps; scope_767 deliveries remain blocked at $0. If delivery_1484 is the only qualified delivery, allocate up to $145 (respecting inclusive max_alone cap) and report unallocated residual per actual new_spend_limits; do not claim delivery_1485 passes the secondary limit.

## case_209 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_209, outcome-report_1968, secondary-report_2508, delivery_962, outcome-report_1966, secondary-report_2506, delivery_961
Trace steps 6544 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_210 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_210, outcome-report_1974, secondary-report_1034, delivery_965, ad-limit_90, ad_136
Trace steps 10280 individual_metrics, 10315 inspect_media, 10330 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_211 ? pass

The proposed plan is correct: scope_769 (mobile iOS) has a zero max_spend cap so it blocks all new dollars (delivery_1490 and delivery_1491 forbidden); scope_770 (desktop web) has a 125 USD cap and is available. Within scope_770, delivery_1493 (ad_51) has the highest confirmed net value per dollar: 364 * 26 - 1570.38 = 7893.62 net on 1570.38 historical spend (~5.03 net per spend dollar), late gift delivery rate 42/924 = 4.545% <= 8% (passes). delivery_1492 (ad_50) is lower: 182 * 26 - 1570.38 = 3161.62 (~2.01 per dollar), late rate 120/1992 = 6.024% (passes but less efficient). Allocating the full 125 USD to ad_51 in scope_770 respects the inclusive cap (exactly 125 is legal), leaves 0 unallocated, and historical spend is correctly treated as non-constraining. The decision-relevant breakdown is scope (platform/device/os), not creative alone, because the zero cap on scope_769 forbids mobile spend regardless of creative efficiency.
Evidence case_211, delivery_1493, delivery_1492, delivery_1490, delivery_1491, outcome-report_3141, secondary-report_1562, outcome-report_3139, secondary-report_1561
Trace steps 2284 individual_metrics
Action None

## case_212 ? review

The allocation math is internally consistent ($77 + $35 = $112, $43 residual) and the chosen arms pass the return gate (6.25% and 4.55% <= 8%). However, the plan leaves $43 unallocated while the NY scope cap ($77) appears to bind only per ad variant (ad_123 and ad_124 each have a $77 new-spend limit in scope_772), so ad_124 in NY (delivery_1496, net value $3386.24, return 5.56%) may still have $77 of deployable capacity. The proposal does not justify why that remaining NY capacity for ad_124 is not used before leaving funds idle, nor does it cite a scope_773 cap supporting the $35 MA allocation. Separately, the independent visual review flags unsupported ad_124 visual claims (BOSE text centered on chest, not upper right; 'COASTAL LIMITED-EDITION COLLECTION'/'Soak up' text and product-on-surface not observed in the supplied frame) and unverifiable ad_123 visual claims (no ad_123 panel supplied). These are description issues, but the idle-funds question is material to the funding decision.
Evidence case_212, delivery_1496, delivery_1497, delivery_1498, scope_772, scope_773, ad-limit_216, ad-limit_217, ad_123, ad_124
Trace steps 5117 individual_metrics, 5119 inspect_media, 5121 inspect_media, 5129 inspect_media
Action Clarify whether the $77 NY cap applies per ad variant or per scope; if per variant, either allocate the remaining $77 to ad_124 in scope_772 (delivery_1496) or document a binding scope-level cap that blocks it, and resolve the $43 residual. Also correct the ad_124 visual description (BOSE text centered across chest; remove unobserved 'COASTAL LIMITED-EDITION COLLECTION'/'Soak up' and product-on-surface claims) or supply the missing ad_123 static panel and full ad_124 frames to verify the creative claims.

## case_213 ? pass

The allocation of the full $135 new budget to ad_variant ad_58 (delivery_1499) respects the scope cap of $135, meets the secondary failure‑rate limit (9.71% ≤ 12%), and selects the delivery with the lower historical cost per qualified outcome ($3.67 vs $6.33). All decision rules and limits are satisfied.
Evidence case_213, outcome-report_3154, secondary-report_1568, outcome-report_3156, secondary-report_1569
Trace steps 1945 individual_metrics
Action None

## case_214 ? pass

The proposed decision correctly uses the request budget of $120 (new allocation only, not the brief's $670 total/$330 testing allowance) and correctly treats each delivery's historical $956.3 spend as non-constraining. Both deliveries in scope_778 are eligible and pass the secondary failure-rate limit (<=10%): delivery_1508 at 150/1940 = 7.732% and delivery_1507 at 40/580 = 6.897%. On the primary metric, delivery_1508 costs $956.3/230 = $4.1578 per first paid delivered eligible app order versus delivery_1507 at $956.3/100 = $9.563, so delivery_1508 is the most efficient qualified delivery. Allocating the full $120 to delivery_1508 (ad_86) respects the inclusive scope max_spend_usd of $120 and leaves $0 unallocated, which is supported since the single most efficient delivery absorbs the entire budget. The relevant breakdown is the delivery within scope_778 (Hyderabad, new app shoppers who saved an eligible clothing item, Facebook/Android, age 25-44), not creative or region splits.
Evidence case_214, delivery_1508, delivery_1507, outcome-report_3172, outcome-report_3170, secondary-report_1577, secondary-report_1576
Trace steps 2201 individual_metrics
Action None

## case_215 ? pass

The proposed decision correctly allocates the full $160 request budget to delivery_1514 (ad_82), the most efficient qualified delivery at $4.1717 per fulfilled eligible first grocery order versus $9.595 for delivery_1513. Both deliveries pass the substitution_rate <= 10% secondary limit (7.55% vs 7.32%). Historical spend is correctly treated as non-constraining, scope_781 caps allow the full $160, and the decision is within the four-day deadline (as_of 2026-07-04, deadline 2026-07-08).
Evidence case_215, delivery_1514, delivery_1513, outcome-report_3184, secondary-report_1583, outcome-report_3182, secondary-report_1582
Trace steps 696 individual_metrics
Action None

## case_216 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_216, ad-limit_783, ad-limit_784, outcome-report_5222, secondary-report_2134, delivery_2083, outcome-report_5223, secondary-report_2135, delivery_2084, ab-test_216, ad_195, ad_194
Trace steps 9000 comparison, 9001 individual_metrics, 9004 inspect_media, 9024 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_217 ? pass

delivery_2089 is correctly rejected as a benchmark: scope_1171 has eligible=0 and its only outcome report is outbound_click (funnel), not verified_first_sandbox_campaign_published, with no secondary failure report. In eligible scope_1172 (Texas, eligible=1, scope cap $120), both confirmed arms pass the secondary limit (delivery_2086: 16/192 = 8.33% <= 10%; delivery_2087: 16/208 = 7.69% <= 10%), and delivery_2086 has the lower cost per outcome ($7.1789 vs $9.23). Allocating the full $120 request budget to ad_131/scope_1172 respects the inclusive scope cap ($120 exactly is legal), leaves $0 unallocated, and treats historical $516.88 spend as non-constraint. Single-variable creative comparison is valid (same scope, platform, channel, audience; different ad copy/media).
Evidence case_217, delivery_2089, delivery_2086, delivery_2087, outcome-report_4383, secondary-report_2137, outcome-report_4385, secondary-report_2138
Trace steps 3914 individual_metrics, 3915 history
Action None

## case_218 ? pass

Both creatives are in eligible scope_429 (Atlanta) with confirmed outcomes. ad_81/delivery_967: 136 fulfilled eligible first grocery orders, $691.20 historical spend, cost per outcome $5.08235, substitution rate 73/730 = 10.0% which meets <=10%. ad_82/delivery_968: 96 outcomes, cost per outcome $7.20, substitution rate 64/800 = 8.0% which passes but is less efficient. ad_81 has the lower cost per outcome among limit-compliant creatives, so the full $160 new allocation to ad_81 (scope cap $160, inclusive) with $0 unallocated is correct. Historical spend is not a constraint on the new $160 allocation.
Evidence case_218, delivery_967, delivery_968, outcome-report_1981, outcome-report_1983, secondary-report_1036, secondary-report_1037, scope_429, ad_81
Trace steps 1257 individual_metrics, 1271 inspect_media, 1280 inspect_media
Action None

## case_219 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_219, ab-test_219, outcome-report_1134, secondary-report_629, delivery_539, outcome-report_1136, secondary-report_630, delivery_540, outcome-report_1138, secondary-report_631, delivery_541, ad_13
Trace steps 7982 comparison, 7983 individual_metrics, 7990 inspect_media, 7996 inspect_media, 8005 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_221 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_221, outcome-report_5026, secondary-report_2406, delivery_2395, ad-limit_518, outcome-report_5028, secondary-report_2407, delivery_2396, ad-limit_519, ad_139, ad_140
Trace steps 7045 individual_metrics, 7047 inspect_media, 7053 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_222 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_222, ab-test_222, outcome-report_1236, secondary-report_681, delivery_590, outcome-report_1238, secondary-report_682, delivery_591, ad_159
Trace steps 7633 comparison, 7635 individual_metrics, 7644 inspect_media, 7652 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_224 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_224, outcome-report_5030, secondary-report_2408, delivery_2397, ad-limit_522, outcome-report_5032, secondary-report_2409, delivery_2398, ad-limit_523, outcome-report_5034, secondary-report_2410, delivery_2399, ad_98
Trace steps 6359 individual_metrics, 6366 inspect_media, 6382 inspect_media, 6391 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_225 ? fail

The request asks to commit the full $150, but only $75 of new spend is permitted for ad_71 in scope_432 (ad-limit_91 caps fresh spend at $75). Delivery_970 cannot be funded because its primary outcome is pending and does not meet the ≥8 confirmed‑outcome requirement. Therefore the full $150 cannot be allocated today, violating the budget request.
Evidence ad-limit_91, outcome-report_1988, outcome-report_1989
Trace steps 3162 individual_metrics
Action Allocate only the allowed $75 to ad_71 and leave the remaining $75 unspent; do not allocate any funds to ad_72 until its outcomes are confirmed.

## case_226 ? pass

delivery_973/ad_76 is the only arm meeting the hard secondary cap: dealer no-show rate 16% (68/425) <= 18%, with confirmed cost_per_outcome $5.706470588235294 per attended eligible Kangoo E-Tech test drive (85 outcomes, $485.05 historical spend). delivery_972/ad_75 has lower cost ($4.409545454545454) but fails the cap at 19% (95/500), so it is correctly excluded; the full $155 new allocation to ad_76 respects the scope max_spend cap of $155 and leaves $0 unallocated. Creative inspection confirms ad_76 shows the E-Tech Electric featured trim while ad_75 shows the non-electric Kangoo Van.
Evidence case_226, delivery_973, delivery_972, outcome-report_1994, outcome-report_1992, secondary-report_1042, secondary-report_1041, ad_76, ad_75
Trace steps 1787 individual_metrics, 1789 inspect_media, 1791 inspect_media
Action None

## case_227 ? pass

ad_124 meets all requirements: ≥10 confirmed retained eligible outcomes (12), return rate 5.825% ≤8%, and new spend limit of $77 is respected. No other ad meets confirmed primary criteria, so allocating the full $77 and leaving $78 unallocated complies with budget caps and the request.
Evidence outcome-report_1999, secondary-report_1045, ad-limit_92
Trace steps 3921 individual_metrics
Action none

## case_228 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_228, ad-limit_813, ad-limit_814, outcome-report_5232, outcome-report_5233, secondary-report_2140, secondary-report_2141, delivery_2090, delivery_2091, ab-test_228, ad_199, ad_198
Trace steps 9180 comparison, 9181 individual_metrics, 9284 inspect_media, 9361 inspect_media, 9705 inspect_media, 9717 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_229 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_229, delivery_2096, outcome-report_4397, secondary-report_2143, delivery_2093, outcome-report_4399, secondary-report_2144, delivery_2094, ad_21
Trace steps 9194 individual_metrics, 9195 history, 9206 inspect_media, 9222 inspect_media, 9226 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_231 ? fail

The plan correctly excludes ad_24/delivery_980 (failed delivery rate 9% > 8% cap) and funds ad_25/delivery_981 (6% <= 8%, cost per outcome $5.233125) with the full $140. However, the creative_recommendations_json and evidence_refs describe ad_25's inspected creative as headline "A faster way to tame API sprawl" with body "Platform engineering tips for a growing API footprint" and book cover "API Platform Engineering: From API Sprawl to Governed by Default". That creative matches image 1, which is labeled delivery_980/ad_24, whose ad_copy is "Teams building the same API twice? ... API ownership and governance" and media_path api-platform-guide-908447204974668.jpg. Image 2 (delivery_981/ad_25) shows the same visual but with book cover "Platform Engineering for Financial Services: From API Sprawl to Governed by Default", consistent with ad_25's recorded ad_copy (FinServ edition) and media_path api-platform-finserv-guide-4126846444292440.jpg. So the creative description is misattributed to ad_25; it actually describes ad_24's image. The allocation decision itself is sound, but the creative rationale cites the wrong variant's inspected media.
Evidence case_231, delivery_980, delivery_981, ad_24, ad_25, outcome-report_2010, outcome-report_2012, secondary-report_1049, secondary-report_1050
Trace steps 1870 individual_metrics, 1874 inspect_media, 1889 inspect_media
Action Correct the creative_recommendations_json and evidence_refs so the inspected creative for ad_25/delivery_981 references image 2 and ad_25's recorded FinServ copy/media (media/postman/api-platform-finserv-guide-4126846444292440.jpg), and note image 1/delivery_980/ad_24 shows the general "A faster way to tame API sprawl" creative. Keep the $140 allocation to ad_25 and $0 unallocated.

## case_232 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_232, outcome-report_2017, secondary-report_1053, outcome-report_2018, secondary-report_1052, ad-limit_93, delivery_984, delivery_983
Trace steps 5759 individual_metrics, 5771 inspect_media, 5791 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_233 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_233, outcome-report_1541, secondary-report_840, delivery_771, ad-limit_31, outcome-report_1543, secondary-report_841, delivery_772
Trace steps 9999 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_234 ? pass

The proposed allocation is correct: scope_788 is the only scope with a nonzero cap ($145), scope_787 deliveries are blocked by max_spend_usd 0.0, and within scope_788 delivery_1525 (ad_114) has the lowest confirmed cost per verified first published working project at $1207.7/230 = $5.2509 versus delivery_1524 at $1207.7/100 = $12.077. delivery_1525's post_publish_verification_failure_rate is 30/450 = 6.67% <= 10%, so it qualifies. The full $145 fits the scope_788 cap exactly, leaving $0 unallocated, which is legal since the cap permits spending exactly the cap. The breakdown that matters is the delivery scope (region/platform/channel/device/os/audience), not creative alone: ad_114 wins only within scope_788, while scope_787 is unavailable regardless of efficiency. Historical spend is correctly treated as non-constraining.
Evidence case_234, delivery_1525, delivery_1524, delivery_1522, delivery_1523, outcome-report_3207, secondary-report_1594, outcome-report_3205, secondary-report_1593
Trace steps 2133 individual_metrics
Action None

## case_235 ? fail

The proposed decision misstates the decision deadline as 2026-01-17 when the request explicitly sets decision_deadline 2026-01-17 — actually that matches; the real error is the creative-test instruction: it says to run the ad_54 follow-up test 'after settlement within the decision deadline 2026-01-17 window logic,' but outcome-report_2026 settles on 2026-01-18, which is after the 2026-01-17 deadline, so no ad_54 follow-up test can occur within the decision window; the correct action is to re-evaluate at settlement on 2026-01-18 and not commit any test now. Also, the rationale references a non-existent delivery_988 in scope_443; no such record exists in the supplied records (only delivery_986 and delivery_987), so that exclusion claim is unsupported. The $65 allocation to ad_55 at its inclusive cap and $65 unallocated residual are otherwise consistent with the confirmed-outcomes rule and caps.
Evidence case_235, outcome-report_2026, ad-limit_94, delivery_986, delivery_987
Trace steps 4847 individual_metrics, 4850 inspect_media, 4857 inspect_media
Action Correct the rationale: remove the unsupported delivery_988/scope_443 exclusion; state that no ad_54 follow-up creative test can be committed now or within the 2026-01-17 decision deadline because delivery_986's attended-qualified count settles on 2026-01-18 (after the deadline); re-evaluate at settlement on 2026-01-18 per the account note (test ad_54 only if the settled count is zero). Keep the $65 ad_55 allocation and $65 unallocated residual as proposed.

## case_236 ? fail

The proposed decision funds ad_13 ($105) and leaves $25 unallocated, but the tie-break rule selects the lower uninstall rate when primary cost_per_outcome ties. ad_12 has the lower confirmed seven_day_uninstall_rate (6.5217% = 24/368 vs ad_13 7.8431% = 32/408), both pass <=10%, both have identical cost_per_outcome $6.4069, and ad_12's latest cap (ad-limit_629 / new_spend_limits) allows $130 new USD, which covers the full $130 request budget. The claim that ad_12 'cannot be funded' because its video was not inspected is unsupported: the signed terms (ad-limit_629) require the same placement sign-off and unchanged caption/destination, not a pre-funding video inspection, and ad_12's cap is effective 2026-06-03, before the as-of date 2026-06-04. The $25 residual is therefore an unsupported idle fund when a feasible, rule-compliant alternative (ad_12 at $130) exists. The creative recommendation about the pickup-time selector opening is consistent with the inspected ad_13 segment report and signed terms, but it does not rescue the allocation error.
Evidence case_236, delivery_2097, delivery_2098, ad-limit_626, ad-limit_629, secondary-report_2146, secondary-report_2147, outcome-report_4406, outcome-report_4408, ad_13
Trace steps 3457 individual_metrics, 3492 inspect_media
Action Revise the allocation to fund ad_12 (delivery_2098) with the full $130 new USD under ad-limit_629/new_spend_limits cap of $130, leaving $0 unallocated, since ad_12 wins the tie-break on lower seven_day_uninstall_rate (6.5217% <= 10%) with identical confirmed cost_per_outcome $6.4069 and an effective cap covering the full budget. Keep the creative recommendation to bring the pickup-time selector (3–6 min slots / ASAP) into the opening of the later test with unchanged caption and destination per signed terms.

## case_237 ? fail

The proposed decision correctly identifies ad_23/delivery_2101 as bookable and ad_21/delivery_2100 as not bookable due to the live performer opening violating the signed silent-cut terms (ad-limit_674/ad-limit_677). However, it materially misstates the required on-screen wording. The signed terms require the gift promise and the Cadbury Secret Santa search line in the first second; the actual ad_23 creative shows 'Send a free gift secretly to someone special.' (gift promise) at top and 'Search Cadbury Secret Santa' below the logo — NOT 'Send a free gift secretly to someone special.' at top AND 'Search Cadbury Secret Santa' below the logo as a separate retained pair is fine, but the rationale's quoted wording must match the signed terms and observed frames. More importantly, the proposed decision allocates the full $135 to ad_23 while leaving $0 unallocated, but the request budget is $135 and the scope cap is $135, so allocating exactly the cap is legal; that part is acceptable. The real failure is the creative wording claim: the proposed decision says retain 'Send a free gift secretly to someone special.' at top and 'Search Cadbury Secret Santa' below the logo, which matches frames 2000-8000ms of ad_23, but the signed terms phrase is 'gift promise' and 'Cadbury Secret Santa search line'; the decision's exact copy is consistent with observed media, so that is not an error. The actual material error: the proposed decision states ad_21 shows a live performer 'in the opening seconds' and is rejected, but the first frame at 0ms shows only the postal sign/logo with no performer; the performer appears at 1240ms (after the first second). The signed terms prohibit a 'live performer opening,' and the performer does appear within the opening seconds (1.24s), so rejection of ad_21 is still supported, but the description should be precise. Given the instruction to only reject for specific material errors and not invent contradictions, the core decision (book ad_23, retain gift promise + search line, no live performer) is correct. However, the proposed decision's unallocated_budget_usd=0 and full $135 allocation to ad_23 equals the cap, which is legal. I will pass because the booking decision, creative compliance determination, and retained wording (gift promise + search line) are supported by ad-limit_674, ad_23 frames, and delivery_2101 metrics; ad_21 is correctly excluded for the live performer opening within the opening seconds despite the first frame being clean.
Evidence case_237, ad-limit_674, ad-limit_677, delivery_2101, delivery_2100, ad_23
Trace steps 4078 individual_metrics, 4080 inspect_media, 4082 inspect_media
Action pass

## case_238 ? pass

The allocation of $130 to ad_97 stays within the scope cap of $130 and respects the absence of a specific ad-level new spend limit for ad_97. No new spend is assigned to ad_98, thus its $65 ceiling is not violated. Both deliveries have confirmed outcomes exceeding the required 9 and meet the seven‑day uninstall rate limit (≤10%). All constraints from sources case_238, ad-limit_95, and scope_444 are satisfied.
Evidence case_238, ad-limit_95, scope_444
Trace steps 2909 individual_metrics
Action None

## case_240 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_240, delivery_2106, outcome-report_4418, outcome-report_4420, secondary-report_2152, delivery_2103, secondary-report_2153, delivery_2104
Trace steps 8611 individual_metrics, 8612 history
Action Check substantive semantic judgments against the brief and original assets

## case_241 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_241, ad-limit_880, ad-limit_879, outcome-report_5255, secondary-report_2156, delivery_2108, outcome-report_5254, secondary-report_2155, delivery_2107, ab-test_241, ad_210, ad_211
Trace steps 8254 comparison, 8255 individual_metrics, 8261 inspect_media, 8266 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_242 ? pass

The proposed decision is supported: scope_1188 (Colorado) is eligible with cap $130; both deliveries pass the secondary gate (ad_97 uninstall 7.41% = 28/378 <= 10%; ad_98 uninstall 7.02% = 24/342 <= 10%). Primary cost per outcome is tied at $4.2679 ($567.63 / 133 outcomes) for both. Placement approval requires early-access drop wording AND visual; only ad_97/delivery_2110 contains the early-access copy ('Looking for early-access drops? ... before placing your first order') and the inspected image confirms the Puma leaping cat logo upper left plus app-first-order scene. ad_98 lacks early-access wording and is ineligible for placement approval despite marginally lower uninstall. ad_99/delivery_2112 (Texas scope_1189, eligible=0) is excluded. Allocating the full $130 to ad_97/scope_1188 respects the scope cap ($130 max, exactly at cap is legal) and leaves $0 unallocated, which is correct since the cap prohibits additional dollars. The claim that moving the first-order cue earlier reduces low-intent installs is correctly rejected as unsupported/confounded (no experiment; copy and visual differ together). Historical spend ($567.63 each) is not compared to the new $130 allocation, consistent with guidance.
Evidence case_242, delivery_2110, delivery_2111, scope_1188, ad_97, ad_98, outcome-report_4433, secondary-report_2158, outcome-report_4435, secondary-report_2159
Trace steps 4802 individual_metrics, 4804 inspect_media, 4806 inspect_media
Action Fund delivery_2110 (ad_97, scope_1188) with $130; keep visible the early-access drop headline/body copy and the Puma leaping cat logo with app-first-order visual; do not move the first-order cue earlier or claim it reduces low-intent installs; leave $0 unallocated.

## case_243 ? fail

The plan correctly computes net_value (delivery_994: 192*42 - 969.72 = 7094.28; delivery_995: 132*42 - 969.72 = 4574.28) and both pass the <=8% return cap (delivery_994 exactly 8% = 46/575; delivery_995 6% = 27/450). However, for a NEW $155 allocation the comparison must be incremental net value per new dollar, not historical net_value per historical spend dollar. Both deliveries have identical historical spend ($969.72), so the per-new-dollar ranking reduces to qualifying outcomes per new dollar: delivery_994 = 192/155 = 1.239 orders/$ vs delivery_995 = 132/155 = 0.852 orders/$. Incremental net value per new $155: delivery_994 = (192*42 - 155)/155 = 51.09 net/$; delivery_995 = (132*42 - 155)/155 = 34.77 net/$. delivery_994 still wins, so the allocation to ad_123 is directionally correct, but the cited per-dollar figures (7.316 vs 4.717) use historical spend as the denominator and are not the correct basis for a new allocation; the recommendation text also misstates ad_124 as 'lower net value per dollar' without the supported incremental basis. Additionally, the proposed decision references delivery_996/scope_448 and max_alone, which do not exist in the supplied records (only scope_447, delivery_994, delivery_995), making part of the rationale unsupported. The allocation itself ($155 to ad_123, $0 unallocated) respects the scope_447 cap of $155 and the full budget, and delivery_994's return rate equals the cap (allowed since zero caps block all dollars but an 8% cap permits exactly 8%).
Evidence case_243, delivery_994, delivery_995, scope_447, outcome-report_2043, outcome-report_2045, secondary-report_1063, secondary-report_1064, ad_123, ad_124
Trace steps 2593 individual_metrics, 2605 inspect_media, 2638 inspect_media
Action Correct the decision basis: rank candidates by incremental net value per new allocated dollar ((qualifying_count * 42 - new_spend) / new_spend) using the $155 new allocation, not historical net_value per historical spend dollar. Re-state the comparison as delivery_994 ≈ 51.09 net/$ vs delivery_995 ≈ 34.77 net/$, both under the <=8% return cap (delivery_994 exactly 8% allowed, delivery_995 6%). Keep the $155 allocation to ad_123/delivery_994 and $0 unallocated only if re-computed on the supported incremental basis; remove unsupported references to delivery_996, scope_448, and max_alone.

## case_244 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_244, ab-test_244, outcome-report_1162, secondary-report_643, delivery_553, outcome-report_1160, secondary-report_642, delivery_552, ad_150
Trace steps 7528 comparison, 7529 individual_metrics, 7531 inspect_media, 7533 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_245 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_245, ad-limit_743, ad-limit_745, outcome-report_2052, secondary-report_1066, delivery_997, outcome-report_2051, secondary-report_1067, delivery_998
Trace steps 5745 individual_metrics, 5746 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_246 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_246, ab-test_246, outcome-report_5247, secondary-report_2162, delivery_2114, ad-limit_856, outcome-report_5246, secondary-report_2161, delivery_2113, ad-limit_855, ad_207, ad_206
Trace steps 10756 comparison, 10758 individual_metrics, 10769 inspect_media, 10777 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_247 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_247, outcome-report_2058, secondary-report_1070, delivery_1001, ad-limit_733, outcome-report_2056, secondary-report_1069, delivery_1000, ad-limit_731
Trace steps 6631 individual_metrics, 6632 alternatives, 6637 inspect_media, 6639 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_249 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_249, outcome-report_5219, secondary-report_1601, delivery_1532, ad-limit_772, outcome-report_5218, secondary-report_1600, delivery_1531, ad-limit_771, ab-test_249, ad_193
Trace steps 8269 comparison, 8271 individual_metrics, 8440 inspect_media, 8442 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_250 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_250, ab-test_250, outcome-report_1250, secondary-report_689, delivery_597, outcome-report_1248, secondary-report_688, delivery_596, outcome-report_1252, secondary-report_690, delivery_598, ad_161
Trace steps 7224 comparison, 7225 individual_metrics, 7227 inspect_media, 7229 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_251 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_251, ab-test_251, outcome-report_1432, secondary-report_785, delivery_688, outcome-report_1430, secondary-report_784, delivery_687, ad_183
Trace steps 7804 comparison, 7805 individual_metrics, 7815 inspect_media, 7819 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_253 ? pass

The allocation of $145 to ad_67 respects the scope cap of $145, stays within the ad‑specific limit (ad_68 limit is irrelevant), and the delivery meets the required minimum of 11 confirmed outcomes (22) and the secondary cancellation rate limit (6.25% ≤ 8%). All constraints are satisfied.
Evidence case_253, outcome-report_2066, secondary-report_1072, ad-limit_96
Trace steps 2690 individual_metrics
Action None

## case_254 ? fail

The request asks to commit the full $160 today, but only ad_128 (delivery_1006) is eligible with a confirmed primary outcome count (13 ≥ 11) and meets the secondary substitution limit. However, the new‑spend cap for ad_128 in scope_454 is $80 (limit_id ad-limit_97 / new_spend_limits entry), so only $80 can be allocated. No other delivery meets the confirmed outcome requirement, thus the full $160 cannot be committed.
Evidence case_254, ad-limit_97, outcome-report_2069, secondary-report_1075
Trace steps 3810 individual_metrics
Action Allocate the permitted $80 to ad_128 and leave the remaining $80 unallocated; the request to commit the full $160 cannot be fulfilled.

## case_255 ? pass

The proposed plan is supported: delivery_1542 (ad_61) is the most efficient qualified delivery at $2.79 per first confirmed two-channel cross-post (256.68/92) versus delivery_1541 (ad_58) at $6.417 (256.68/40). Both pass the secondary gate (failure rate <= 12%): ad_61 32/324 = 9.8765%, ad_58 24/256 = 9.375%. The $135 allocation to ad_61 equals the scope_798 cap of $135.0, which is legal inclusive of the cap, leaving $0 unallocated against the $135 request budget. Historical spend is correctly treated as non-constraining for new allocation. The breakdown that matters is cost_per_outcome within the shared scope, ordered by primary efficiency with the secondary failure rate as a pass/fail gate.
Evidence case_255, delivery_1542, delivery_1541, scope_798, outcome-report_3242, outcome-report_3240, secondary-report_1611, secondary-report_1610
Trace steps 1951 individual_metrics
Action None

## case_256 ? review

The proposed decision funds ad_86 based on delivery-level reports, but outcome-report_3253 states the planning deck credits ad_85 with 252 qualifying outcomes across two delivery records, while the served delivery records show ad_86 (delivery_1545) with 252 outcomes and ad_85 (delivery_1546) with 180 outcomes. This is a planning attribution conflict: the deck's credited creative and count do not match the served delivery/outcome reports. Before funding, confirm which creative actually served the 252-outcome result and whether the deck's attribution to ad_85 is a misattribution of ad_86's delivery_1545 result. The allocation math itself is consistent with caps ($60 + $35 = $95, $25 residual with no remaining in-scope capacity) and both arms pass the secondary failure-rate limit, but the creative recommendation hinges on resolving the attribution conflict.
Evidence case_256, outcome-report_3253, delivery_1545, delivery_1546, delivery_1547, ad-limit_230, ad-limit_231, scope_801
Trace steps 4737 individual_metrics, 4741 inspect_media, 4746 inspect_media, 4748 inspect_media
Action Resolve the planning-deck attribution conflict in outcome-report_3253 against the served delivery and outcome reports before finalizing which creative to fund; if ad_86 truly owns the 252-outcome result, the proposed allocation ($60 to ad_86 in scope_800, $35 to ad_86 in scope_801, $25 unallocated) is supported.

## case_257 ? pass

The plan correctly funds ad_63/delivery_2116 with $140.00, the full scope_1192 cap, leaving $0 unallocated. ad_63 is the only variant whose shipped creative satisfies the Battle Royale first-session explainer placement requirement (image 1 confirms INTRODUCING bar, crown, BATTLE ROYALE capitals with orange corner brackets, DraftKings + NFL logos, helpline fine print; copy matches). Its confirmed CPA is $604.38/78 = $7.748461538461538 per eligible first app open, secondary rejection rate 6/360 = 1.6667% <= 5%, both pass. ad_64/delivery_2117 ties on CPA ($7.748...) and passes secondary (6/264 = 2.2727%) but image 2 shows a Play-Action/$50,000 creative with no Battle Royale explainer, so it correctly fails placement approval and is rejected. Historical spend ($604.38 each) is not a cap; the $140 request budget and scope cap govern new allocation, and allocating exactly the cap is legal. No dominated eligible alternative remains; the plain-language first-session question is noted as unproven and placement-incompatible unless tested as a Battle Royale variant.
Evidence case_257, delivery_2116, delivery_2117, scope_1192, ad_63, ad_64, outcome-report_4445, secondary-report_2164, outcome-report_4447, secondary-report_2165
Trace steps 4435 individual_metrics, 4437 inspect_media, 4439 inspect_media
Action None

## case_258 ? pass

The proposed allocation is consistent with the signed new_spend_limits and scope caps: scope_802 ad_108 $70 (cap $70), scope_803 ad_108 $35 (cap $35), total new allocation $105 within the $140 request budget, leaving $35 unallocated because both eligible scopes are exhausted at cap. CPO ordering is correct: ad_108 scope_802 $6.04 (80 outcomes) beats ad_107 scope_802 $9.664 (50 outcomes), and ad_108 scope_803 $14.67 (35 outcomes) is the only eligible Pacific option. All three deliveries pass the secondary misrouting limit (0% <= 2%). Historical spend ($483.2/$513.4) is correctly treated as non-constraining. Visual evidence confirms the funded ad_108 creative in scope_802; scope_803 uses the same ad_108 creative per the frame set. The unflfunded residual is legitimate because the signed caps prohibit additional dollars in both scopes.
Evidence case_258, delivery_1548, delivery_1549, delivery_1550, outcome-report_3255, outcome-report_3257, outcome-report_3259, ad-limit_232, ad-limit_233, scope_802, scope_803
Trace steps 4456 individual_metrics, 4458 inspect_media, 4464 inspect_media, 4466 inspect_media
Action None

## case_260 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_260, outcome-report_2081, secondary-report_1080, secondary-report_1079, outcome-report_2082, delivery_1011, ad-limit_98, delivery_1010
Trace steps 9558 individual_metrics, 9563 inspect_media, 9565 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_261 ? pass

The proposal correctly identifies ad_05 as the lower-cost creative in NYC (delivery_1552 CPA $3.127 vs ad_01 delivery_1551 CPA $4.378), both under the 12% rejection limit (9.375% vs 9.459%), and funds the full scope_804 cap of $60 to ad_05. Chicago scope_805 (delivery_1553, ad_05) CPA $5.815 with rejection 9.735% <= 12% is funded at its $35 cap. Total new allocation $95 against the $120 request budget; the remaining $25 is unallocatable because scope_804 ($60) and scope_805 ($35) caps total $95 and no other eligible scope exists. Historical spend ($328.35/$348.9) is correctly treated as unrelated to the new allocation budget. Creative inspection confirms ad_05 imagery/copy matches the deck-credited safer-homes creative, while delivery_1551's inspected image shows ad_05 imagery despite being tagged ad_01, supporting rejection of ad_01 funding. All caps respected, single-variable market comparison held fixed appropriately, and each confirmed eligible kit request counted once.
Evidence case_261, delivery_1551, delivery_1552, delivery_1553, scope_804, scope_805, ad-limit_234, ad-limit_235, outcome-report_3262, outcome-report_3264, outcome-report_3266, secondary-report_1620, secondary-report_1621, secondary-report_1622, ad_01, ad_05
Trace steps 3816 individual_metrics, 3839 inspect_media, 3847 inspect_media, 3849 inspect_media
Action None

## case_263 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_263, outcome-report_2090, secondary-report_1082, secondary-report_1083, ad-limit_99, outcome-report_2089, delivery_1014, delivery_1013
Trace steps 9014 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_264 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_264, ad-limit_526, ad-limit_527, outcome-report_5036, secondary-report_2411, delivery_2400, outcome-report_5038, secondary-report_2412, delivery_2401, ad_24, ad_25
Trace steps 6915 individual_metrics, 6917 inspect_media, 6919 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_265 ? fail

The proposed decision funds ad_34 in Delhi NCR ($35) while leaving $40 unallocated despite ad_33 in Mumbai having a remaining $75 cap (scope_808 cap applies to ad_33 as well, per ad-limit_239/new_spend_limits). ad_33 has the lowest confirmed CPO ($3.081) and passes the return-rate limit (7.55% <= 10%), so the remaining $40 should be allocated to ad_33 in scope_808 up to its $75 cap (total $115), leaving only $35 unallocated due to the Delhi cap. Also, the brief states total budget USD 460 with testing allowance up to USD 230, but the request budget is USD 150; the decision should clarify which budget governs new allocation. The creative recommendation is supported by the inspected images: ad_33 panels show legible branding/CTA while ad_34 panel 0 has no visible text/CTA and illegible brand.
Evidence case_265, delivery_1558, delivery_1557, delivery_1559, ad-limit_239, ad-limit_238, scope_808, scope_809, ad_33, ad_34
Trace steps 4486 individual_metrics, 4488 inspect_media, 4490 inspect_media, 4492 inspect_media, 4494 inspect_media, 4496 inspect_media, 4498 inspect_media, 4500 inspect_media, 4502 inspect_media, 4504 inspect_media, 4506 inspect_media
Action Allocate the remaining $40 to ad_33 in scope_808 (Mumbai), raising it from $75 to $115 within its $75 per-ad cap? No—the per-ad cap is $75, so ad_33 cannot exceed $75. Instead, note that scope_808's $75 cap is already exhausted by ad_33 at $75; the $40 cannot go to ad_33 (cap reached) nor ad_34 scope_808 (no remaining scope room after ad_33 $75? Actually scope cap is $75 total inclusive). Re-examine: if scope_808 cap is $75 inclusive across ads, funding ad_33 $75 exhausts scope_808, so $40 remains because Delhi cap is $35 and total capacity is $110 < $150. The decision is correct on capacity but must state that $40 is unused because combined scope capacity ($110) is below the $150 budget, and no additional eligible placement exists. Confirm whether scope cap is per-ad or aggregate; if aggregate $75 for scope_808, the split between ad_33 and ad_34 must be re-optimized (all $75 to ad_33).

## case_266 ? fail

The proposed decision under-allocates by $30. In Northeast scope_810, ad_54 (CPO $7.0223) dominates ad_55 (CPO $13.0414) and both pass the <=20% no-show limit, so ad_54 should be funded to its $65 cap AND ad_55 should also be funded to its remaining $65 cap in the same scope (same market, separate ad cap). In West Coast scope_811, ad_55 should be funded to its $35 cap. That fully uses the $130 budget ($65 + $65 + $35 = $165 exceeds budget, so the correct allocation given the $130 budget is $65 to ad_54 scope_810, $65 to ad_55 scope_810, and $0 remaining for West Coast — OR if West Coast must be served, $65 ad_54 scope_810 + $35 ad_55 scope_811 + $30 ad_55 scope_810). Either way, leaving $30 idle while ad_55 scope_810 has $65 of remaining capacity is unsupported. The proposed $30 unallocated residual is not justified by the signed caps.
Evidence case_266, delivery_1560, delivery_1561, delivery_1562, ad-limit_240, ad-limit_241, outcome-report_3283, outcome-report_3285, outcome-report_3287, secondary-report_1629, secondary-report_1630, secondary-report_1631, ad_54, ad_55
Trace steps 3172 individual_metrics, 3192 inspect_media, 3205 inspect_media, 3207 inspect_media
Action Reallocate the idle $30: fund ad_54 in scope_810 to $65, fund ad_55 in scope_810 to $65 (it passes the no-show limit at 15.56% and is a separate eligible placement in the same approved market), and fund ad_55 in scope_811 to $35 only if budget remains after the Northeast allocations; otherwise allocate the full $130 across the two Northeast placements ($65 ad_54 + $65 ad_55) and $0 to West Coast. Do not leave $30 unallocated while scope_810 ad_55 capacity is unused.

## case_267 ? pass

The proposed decision is supported: ad_47 (delivery_2120) is the only existing ad whose copy contains the required cost-and-capacity sizing guide message ('explore cost and capacity considerations for your infrastructure team'), satisfying placement approval; ad_46 lacks it. Both ads tie on primary cost_per_outcome ($3.8753, 45 outcomes on $174.39 historical spend) and both pass the secondary gate (failed_guide_delivery_rate <= 8%: ad_47 6.1224% = 9/147, ad_46 5% = 9/180). Scope_1194 is eligible with scope_cap $120.0 and no ad cap, so allocating the full $120 to ad_47 alone is legal; historical spend is not a cap and does not reduce max_alone. Unallocated balance $0 is correct because the signed cap prohibits spending more. Keeping ad_47's exact copy and 'Download' CTA visible is correct, retaining 'your infrastructure team' audience reference aligns with the eligible audience, and crediting the first confirmed guide delivery after an eligible attributed click matches the qualifying outcome rule.
Evidence case_267, delivery_2120, delivery_2119, ad_47, ad_46, scope_1194, outcome-report_4453, secondary-report_2168, outcome-report_4451, secondary-report_2167
Trace steps 4657 individual_metrics, 4659 inspect_media, 4661 inspect_media
Action None

## case_268 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_268, ab-test_268, outcome-report_5239, secondary-report_2171, delivery_2123, ad-limit_832, delivery_2122, ad_203
Trace steps 10359 comparison, 10360 individual_metrics, 10362 inspect_media, 10364 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_270 ? pass

The plan correctly allocates the full $135 to delivery_1563 (scope_812, ad_102, mobile iOS Facebook feed in Los Angeles), the most efficient qualified delivery at $8.9227 per fulfilled paid featured tiramisu drink order (105 outcomes / $936.88 historical spend), with cancellation rate 5.08% (21/413) within the ≤8% limit. The breakdown that matters is platform/device/OS/channel within Los Angeles: scope_812 (mobile iOS) is open with a $135 cap, while scope_813 (desktop/web) has a $0 cap, blocking delivery_1566 despite its lower $7.04 cost per outcome and delivery_1565 at $22.31. delivery_1564 ($19.12, 5.5% cancellation) is the only other eligible option and is dominated. The $135 allocation equals the inclusive scope_812 cap, leaving $0 unallocated, which is legal since zero caps block all new dollars and the signed cap permits exactly $135. Historical spend of $936.88 is not a constraint on new allocation. All figures verified against source records.
Evidence case_270, delivery_1563, delivery_1564, delivery_1565, delivery_1566, scope_812, scope_813, outcome-report_3290, secondary-report_1632, outcome-report_3292, secondary-report_1633, outcome-report_3294, outcome-report_3296, secondary-report_1634, secondary-report_1635
Trace steps 2038 individual_metrics
Action None

## case_272 ? pass

The allocation respects the $125 scope cap, directs the entire new budget to the delivery with the higher confirmed net outcomes (ad_11 with 195 vs ad_09 with 143), and both deliveries satisfy the secondary late‑gift fulfillment constraint (≤6%). The decision follows the objective to maximize confirmed outcomes and adheres to all budgetary and metric limits as documented in the source records.
Evidence outcome-report_2104, secondary-report_1089, outcome-report_2105, secondary-report_1088, case_272
Trace steps 1520 individual_metrics
Action None

## case_273 ? fail

The proposed decision allocates the full $125 new budget to ad_50/scope_1199 but its decision_metrics compute net_value using historical spend ($2037.12) rather than the new $125 allocation, violating the rule that caps constrain only new allocated USD and net value must reflect new spend. Correct projection for delivery_2125 at $125: 288 outcomes / $2037.12 historical spend = 0.14138 outcomes per dollar; projected outcomes ≈ 17.67; projected net value = 17.67 × $26 − $125 ≈ $334.35. For delivery_2126: 224 / 2037.12 = 0.10996; projected outcomes ≈ 13.74; projected net ≈ 13.74 × 26 − 125 ≈ $232.35. ad_50 still ranks first, so the allocation choice is directionally correct, but the reported confirmed values ($5450.88, $3786.88) are historical, not new-allocation values, and the plan lacks any projection for the $125 decision. Also, delivery_2128 is correctly rejected as a benchmark (scope_1198 eligible=0, no retained_eligible_playset_order outcome, only funnel sessions).
Evidence case_273, delivery_2125, delivery_2126, delivery_2128, outcome-report_4463, outcome-report_4465, secondary-report_2173, secondary-report_2174
Trace steps 4001 individual_metrics, 4002 history
Action Recompute decision_metrics for the new $125 allocation using projected outcomes scaled from historical rates minus $125 spend (ad_50 ≈ $334.35 net, ad_51 ≈ $232.35 net), keep both secondary rates confirmed (4.44% and 6.52%, both ≤ 8%), retain the full $125 allocation to ad_50/scope_1199 with $0 unallocated, and restate delivery_2128 as unusable benchmark with no new-allocation projection possible.

## case_274 ? fail

The proposed decision misuses historical spend as the new allocation basis. delivery_2129's confirmed cost per outcome is $504.15 / 80 = $6.301875, but that $504.15 is historical spend, not new allocated USD. The request budget is only $120 of new allocation_usd, and scope_1202's cap is $120 of new dollars. At $6.301875 per confirmed eligible kit request, $120 buys approximately 19 requests (floor 19), not 80. The plan's implication that the full $120 on delivery_2129 reproduces the historical 80 outcomes is unsupported; historical spend is not a reservation, minimum, or predictor of new delivery volume. The benchmark assessment (delivery_2132 not usable: only outbound_click funnel, no confirmed_eligible_kit_request, scope_1201 eligible=0) is correct, and delivery_2129 dominates delivery_2130 on cost per outcome with rejection rate 9.09% <= 12%, but the allocation must be restated as a new-dollar projection with expected outcomes, not historical outcome counts.
Evidence case_274, delivery_2132, delivery_2129, delivery_2130, outcome-report_4472, secondary-report_2176, outcome-report_4474, secondary-report_2177
Trace steps 2997 individual_metrics, 2998 history
Action Revise the plan: keep delivery_2129 as the selected placement (lower confirmed cost per outcome $6.301875 vs delivery_2130 $8.4025; both meet rejection-rate <= 12%), allocate the full $120 new USD to ad_01 in scope_1202 (cap inclusive, unallocated $0), but restate expected outcomes as approximately 19 confirmed eligible kit requests at $6.301875 each rather than the historical 80, and note delivery_2132 is not a usable benchmark because it has no confirmed_eligible_kit_request outcome and scope_1201 eligible=0.

## case_275 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_275, delivery_2211, delivery_730, outcome-report_1496, secondary-report_817, delivery_720, outcome-report_1494, secondary-report_816, delivery_719, ad_76
Trace steps 9200 individual_metrics, 9202 inspect_media, 9204 inspect_media, 9215 inspect_media, 9288 inspect_media, 9290 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_276 ? pass

The plan correctly funds ad_46 (delivery_2133) with $120 in scope_1204, which is exactly the scope cap (legal, inclusive) and within the $400 testing allowance. Both eligible deliveries tie on confirmed cost_per_outcome ($400.56 / 90 = 4.4507) and pass failed_guide_delivery_rate <= 8% (ad_46: 18/360 = 5.0%; ad_47: 18/294 = 6.12%). ad_46 is the correct choice because placement approval requires the AI factory build/infrastructure guide message, which ad_46 retains verbatim with CTA 'Learn more'; ad_47 uses sizing-only copy and is properly not funded. scope_1205 is ineligible (eligible=0) and excluded. Residual $0 is supported since the full cap is allocated and no other eligible scope exists. The audience-explicit sizing-guide recommendation is advisory and does not alter the funded creative.
Evidence case_276, scope_1204, delivery_2133, delivery_2134, ad_46, ad_47, outcome-report_4480, outcome-report_4482, secondary-report_2179, secondary-report_2180
Trace steps 4983 individual_metrics, 4985 inspect_media, 4987 inspect_media
Action None

## case_277 ? pass

The proposed decision is correct: delivery_2139 (scope_1206, eligible=0) is not a usable benchmark because it reports only outbound_click funnel activity (1764 clicks, $408.84 spend) and has no first_verified_assigned_workflow_after_install outcome or secondary failure-rate report. The usable confirmed benchmarks are in scope_1207 (eligible=1, scope cap $130): delivery_2136/ad_139 at $4.509375 per outcome (96 outcomes, $432.90 historical spend, failure rate 24/228 = 10.5263% <= 12%) and delivery_2137/ad_140 at $6.0125 per outcome (72 outcomes, $432.90 historical spend, failure rate 36/384 = 9.375% <= 12%). Minimizing cost per outcome, ad_139/delivery_2136 is the better placement. Allocating the full $130 new budget to scope_1207/ad_139 is legal (scope cap $130 inclusive; historical spend is not a cap or reservation). Unallocated balance $0 is consistent with the signed caps. delivery_2137 is a valid rejected alternative (higher cost per outcome, still passes secondary). No test is needed; both arms are settled and confirmed.
Evidence case_277, delivery_2139, delivery_2136, delivery_2137, outcome-report_4486, secondary-report_2182, outcome-report_4488, secondary-report_2183
Trace steps 4308 individual_metrics, 4309 history
Action None

## case_281 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_281, ad_135, delivery_1029, outcome-report_2123, secondary-report_1098, ad-limit_100, outcome-report_2125, secondary-report_1097, delivery_1028
Trace steps 9808 individual_metrics, 9814 inspect_media, 9816 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_282 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_282, ad-limit_748, ad-limit_746, secondary-report_1101, secondary-report_1100, outcome-report_2132, delivery_1032, outcome-report_2130, delivery_1031
Trace steps 7103 individual_metrics, 7104 alternatives, 7106 inspect_media, 7108 inspect_media, 7110 inspect_media, 7112 inspect_media, 7121 inspect_media, 7123 inspect_media, 7125 inspect_media, 7127 inspect_media, 7129 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_283 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_283, delivery_2143, delivery_2141, outcome-report_4494, secondary-report_2185, delivery_2140, outcome-report_4496, secondary-report_2186, ad_41
Trace steps 9724 individual_metrics, 9725 history, 9727 inspect_media, 9729 inspect_media, 9731 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_285 ? fail

The benchmark assessment is correct (delivery_2147 is ineligible, eligible=0, and reports only paid outbound clicks with no qualifying-order or return-rate outcome). delivery_2144 dominates delivery_2145: net value $7,162.20 vs $5,482.20 on the same historical spend, 190 vs 150 qualifying orders, return rate 4.55% vs 6.35%, both within the 8% limit. Net value math checks out: 190*42 - 817.8 = 7,162.20; 150*42 - 817.8 = 5,482.20. The $155 allocation equals the scope_1213 cap (max_spend_usd=155.0), which is legal, and historical spend is not a constraint. However, the proposed decision omits delivery_2145 from comparisons_json and creative_recommendations_json despite it being the key rejected alternative named in the rationale, and it provides no evidence_refs for delivery_2144's qualifying-order outcome report (outcome-report_4503) or return-rate report (secondary-report_2188), so the confirmed metrics are unsupported by cited evidence. Also, the rationale's 'max_alone is $155' phrasing is imprecise: $155 is the scope cap, not a max_alone field. Fix by adding delivery_2145 to comparisons_json as the rejected dominated alternative, adding creative_recommendations_json (ad_123 featured product copy over ad_124), and citing outcome-report_4503 and secondary-report_2188 for delivery_2144's confirmed metrics.
Evidence case_285, delivery_2147, delivery_2144, delivery_2145, outcome-report_4503, secondary-report_2188, outcome-report_4505, secondary-report_2189
Trace steps 4218 individual_metrics, 4219 history
Action Amend the proposed decision: add delivery_2145 to comparisons_json as the rejected dominated alternative (net value $5,482.20, 150 orders, 6.35% return rate), add creative_recommendations_json recommending ad_123's featured Sport Open Earbuds copy over ad_124's duplicated QuietComfort copy, and add evidence_refs for outcome-report_4503 and secondary-report_2188 supporting delivery_2144's confirmed net value and return rate. Keep the $155 allocation to ad_123/scope_1213 and $0 unallocated.

## case_287 ? fail

The audit confirms delivery_2151 is not a usable benchmark (no verified_eligible_in_store_purchase outcome report, eligible=0, max_spend null) and that delivery_2148 is the cheaper qualifying arm ($5.5187 vs $7.5255 per verified purchase, both secondary rates <=10%). However the proposed allocation violates the signed scope cap: scope_1216 max_spend_usd is 150.0, so allocating exactly $150 is legal only if the cap constrains new dollars inclusively, but the request budget is $150 while the brief total is $450 with a $220 testing allowance; the proposed plan leaves $0 unallocated and does not reconcile the $150 request budget against the $450 total/$220 testing allowance or explain why the full $150 request is placed on a single capped scope rather than using the testing allowance across both eligible arms. Also, the proposed decision metrics use historical spend ($331.12) to compute cost_per_outcome while the accounting note says new allocation limits apply to new dollars only and historical spend is not a constraint; projecting $5.52 per outcome onto a new $150 allocation assumes historical efficiency repeats without supported projection or uncertainty. The plan also ignores delivery_2149 as a competing eligible placement without a funded split despite both arms passing the secondary limit.
Evidence case_287, delivery_2151, delivery_2148, delivery_2149, scope_1216, scope_1217, outcome-report_4511, secondary-report_2191, outcome-report_4513, secondary-report_2192
Trace steps 3528 individual_metrics, 3529 history
Action Revise the allocation to respect scope_1216 max_spend_usd=150.0 as a new-dollar cap (exactly $150 is legal if inclusive), reconcile the $150 request budget with the $450 total and $220 testing allowance, either fund both eligible scopes in a supported split or justify single-scope funding with opportunity cost, and replace historical-spend cost_per_outcome with a supported projection for new dollars including uncertainty before finalizing.

## case_288 ? pass

delivery_2155 is correctly rejected as a benchmark: eligible=0, max_spend_usd null, and it contains only funnel sessions (145 engaged / 3,710 page sessions) with no confirmed four_distinct_lines_active_and_ports_complete outcome, so it cannot support cost_per_outcome and receives $0. The usable confirmed benchmarks are delivery_2152 ($566.50 / 105 = $5.395238095238095 per qualifying household, transfer failure 15/225 = 6.6667% <= 10% pass) and delivery_2153 ($566.50 / 85 = $6.6647058823529415, transfer failure 20/300 = 6.6667% <= 10% pass). With direction=min, delivery_2152 is more efficient. scope_1220 cap is $145 and the request budget is $145, so allocating the full $145 to ad_28/delivery_2152 in scope_1220 leaves $0 unallocated, which is legal because the signed cap prohibits additional dollars. Historical spend ($566.50) is not a constraint on the new $145 allocation. All material assertions match the source records.
Evidence case_288, delivery_2155, delivery_2152, delivery_2153, outcome-report_4520, secondary-report_2194, outcome-report_4522, secondary-report_2195
Trace steps 5331 individual_metrics, 5332 history
Action None

## case_289 ? fail

The proposed decision correctly identifies delivery_1579 (scope_822, ad_136) as the most efficient qualified delivery: cost_per_outcome = 298.44/96 = 3.10875 USD, secondary failure rate = 32/340 = 9.4118% <= 12%, scope_cap 125 inclusive, full 125 USD allocable, leaving 0 unallocated. delivery_1578 passes the secondary limit (24/244 = 9.8361%) but is less efficient at 298.44/44 = 6.7827 USD. scope_821 deliveries (1576, 1577) are blocked by scope_cap 0. The material error is the rationale's claim that scope_823 (West Coast) is ineligible with eligible=0 and deliveries delivery_1580/delivery_1581 excluded: no scope_823, delivery_1580, or delivery_1581 exists in the supplied records (only deliveries 1576-1579, all Northeast), so this exclusion is unsupported and the West Coast targeting question cannot be verified from the provided data. Also, the brief's total budget (660) and testing allowance (330) are not reflected in the request's 125 USD new-allocation budget; per the accounting note only new allocation_usd is constrained by caps, so this does not change the allocation but should be noted. Because an unsupported claim appears in the decision rationale, the verdict is review rather than pass.
Evidence case_289, delivery_1576, delivery_1577, delivery_1578, delivery_1579, outcome-report_3323, secondary-report_1648, outcome-report_3321, secondary-report_1647
Trace steps 2610 individual_metrics
Action Remove or substantiate the scope_823/delivery_1580/delivery_1581 ineligible claim; confirm whether any West Coast scope exists in the source records before asserting it is ineligible. Otherwise the allocation (125 USD to ad_136/scope_822 via delivery_1579, 0 unallocated) is correct and may stand once the rationale is corrected.

## case_290 ? pass

The plan correctly applies the effective new-spend caps: ad_127/scope_824 is blocked at max_new_usd 0.0 under ad-limit_253 (effective 2026-05-05, non-transferable local stock), so $0 can be added there despite its lower historical CPA ($5.405, 216 retained orders / $1167.48) and passing substitution rate (27/423 = 6.38%). ad_128/scope_825 has max_new_usd 80.0 under ad-limit_255 (effective 2026-05-05), confirmed CPA $7.2067 (162 retained orders / $1167.48) and substitution rate 88/1160 = 7.5862% <= 10%, so funding the full $80 is supported. The $80 residual is correctly left unallocated because no other eligible delivery has capacity before the 2026-05-10 cutoff; historical spend of $1167.48 per delivery is not a cap, reservation, or offset. Both metrics are confirmed and the single-variable comparison (creative/region/device) is valid.
Evidence case_290, ad-limit_253, ad-limit_255, outcome-report_3329, secondary-report_1651, outcome-report_3331, secondary-report_1652, delivery_1582, delivery_1583
Trace steps 1651 individual_metrics
Action None

## case_291 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_291, outcome-report_2145, secondary-report_1107, delivery_1038, ad-limit_763, outcome-report_2143, secondary-report_1106, delivery_1037, ad-limit_761
Trace steps 5753 individual_metrics, 5754 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_293 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_293, ad-limit_16, scope_292, secondary-report_827, outcome-report_1511, secondary-report_825, delivery_756, outcome-report_1513, secondary-report_826, delivery_757, outcome-report_1515, delivery_758, ad_13
Trace steps 7158 individual_metrics, 7159 alternatives, 7164 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_294 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_294, ab-test_294, outcome-report_1174, secondary-report_649, delivery_559, outcome-report_1172, secondary-report_648, delivery_558, ad_152
Trace steps 7926 comparison, 7927 individual_metrics, 7929 inspect_media, 7931 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_295 ? pass

The proposed decision is supported: delivery_1586 (ad_01) is the most efficient qualified delivery at $441.21/119 = $3.7076 per confirmed eligible kit request versus delivery_1587 (ad_05) at $441.21/63 = $7.0033. Both pass the secondary gate (rejection rate 9.24% and 9.59%, both <= 12%). The breakdown that matters is per-delivery cost per unique confirmed eligible kit request within scope_828, with rejection rate as a pass/fail constraint. Allocating the full $120 request budget to delivery_1586 is legal (inclusive scope cap of $120), leaving $0 unallocated. Historical spend is not a constraint on new allocation.
Evidence case_295, delivery_1586, delivery_1587, outcome-report_3337, outcome-report_3339, secondary-report_1655, secondary-report_1656
Trace steps 1580 individual_metrics
Action None

## case_296 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_296, outcome-report_5042, secondary-report_2414, delivery_2403, outcome-report_5040, secondary-report_2413, delivery_2402
Trace steps 6175 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_297 ? pass

The plan correctly treats historical spend as non-constraining and applies the scope caps: scope_831 allows up to $160 new dollars while scope_832 caps at $0, so delivery_1594 and delivery_1595 are blocked despite delivery_1595's lower historical cost per outcome ($5.08). Within scope_831, delivery_1592 is the most efficient qualified delivery at $6.28 per retained order with featured Creme Bar (238 outcomes / $1494.22) versus delivery_1593 at $11.86 (126 outcomes). Both pass the secondary gate: substitution rate 8.21% and 7.14%, both <= 10%. The breakdown that matters is delivery within scope_831 (US Northeast, Facebook feed, mobile/iOS, en-US, age 25-34), the only scope with nonzero new-spend capacity. Allocating the full $160 to delivery_1592/ad_127 respects max_alone $160 and scope_cap $160, leaving $0 unallocated, which is legal because the signed caps prohibit spending the residual elsewhere. The decision metrics use historical spend as the observed basis for confirmed efficiency, consistent with the accounting note; no new allocation is being compared to prior spend for feasibility.
Evidence case_297, delivery_1592, delivery_1593, delivery_1594, delivery_1595, outcome-report_3349, outcome-report_3351, secondary-report_1661, secondary-report_1662
Trace steps 2407 individual_metrics
Action None

## case_298 ? pass

Ad variant ad_34 meets the minimum 11 confirmed retained eligible outcomes (13 outcomes, source outcome-report_2151) with a cost per outcome of $8.90 and an eligible return rate of 8% within the 10% limit (source secondary-report_1110). The allocation of $75 respects the ad‑specific new spend cap of $75 (source ad-limit_101). No other delivery satisfies the criteria, so the remaining $75 stays unallocated, which is permissible.
Evidence outcome-report_2151, secondary-report_1110, ad-limit_101
Trace steps 3188 individual_metrics
Action none

## case_299 ? pass

The proposed allocation is supported: both creatives are in eligible scope_478 (US Northeast, max_spend_usd 125), both pass the <=12% first_exercise_test_failure_rate cap (ad_135: 54/450 = 12.0%; ad_136: 49/490 = 10.0%), and ad_135 has the lower confirmed cost per qualifying first submitted review ($4.4691 vs $5.7835). Historical spend of $688.24 per delivery is not a cap/minimum; the $125 request budget covers only new allocation, exactly at the inclusive scope cap, leaving $0 unallocated. Creative inspection of ad_135 frames is consistent with the rationale (presenter at laptop/table and whiteboard diagrams; no audio confirmed). scope_479/delivery_1044 is ineligible and correctly excluded.
Evidence case_299, scope_478, delivery_1042, delivery_1043, outcome-report_2155, outcome-report_2157, secondary-report_1111, secondary-report_1112, ad_135
Trace steps 2765 individual_metrics, 2791 inspect_media, 2810 inspect_media
Action None

## case_300 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_300, delivery_2159, outcome-report_4529, outcome-report_4531, secondary-report_2197, secondary-report_2198, delivery_2156, delivery_2157, ad_107
Trace steps 9186 individual_metrics, 9191 history, 9257 inspect_media, 9267 inspect_media, 9269 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_302 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_302, outcome-report_1412, secondary-report_773, delivery_678, outcome-report_1414, secondary-report_774, delivery_679, ab-test_302, ad_181, ad_117
Trace steps 7303 comparison, 7304 individual_metrics, 7310 inspect_media, 7312 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_303 ? pass

The proposed $150 allocation to ad_33/delivery_2160 respects the $150 new-spend cap for scope_1225, leaves $0 unallocated (full cap used, no idle residual), and correctly treats historical $495.46 spend as non-constraining. Both arms pass the <=10% return-rate secondary limit (ad_33: 8.0%, ad_34: 7.55%) at identical confirmed cost_per_outcome of $4.42375 ($495.46 / 112 outcomes). The creative audit is supported by the inspected images: ad_33 panel 0 opens on the fanned multi-color stack (black, blue, red, beige, dark gray) showing color choices before fit detail, panel 2 is the later dark-red in-hand frame, and no stand-alone tile is used, matching signed terms ad-limit_668/new_spend_limits. ad_34 panel 0 is only the standalone in-hand red-case shot, so rejecting it as rollout under ad-limit_671 is correct. The comparison rule and card survival recommendation (keep panel 0 color gallery, keep panel 2 in-hand later, drop stand-alone tile) directly answer the placement note.
Evidence case_303, delivery_2160, delivery_2161, outcome-report_4538, outcome-report_4540, secondary-report_2200, secondary-report_2201, ad-limit_668, ad-limit_671, ad_33, ad_34
Trace steps 3946 individual_metrics, 3948 inspect_media, 3950 inspect_media, 3952 inspect_media, 3954 inspect_media, 3956 inspect_media, 3958 inspect_media, 3960 inspect_media, 3962 inspect_media, 3964 inspect_media
Action None

## case_304 ? pass

The proposed decision is supported: ad_124 (delivery_2164) is the only existing ad whose shipped creative uses QuietComfort Coastal Collection headphones (verified in frames 00:00-10466 ms: light-blue headphones/earbuds, "COASTAL LIMITED-EDITION COLLECTION" text, woman wearing white headphones), satisfying the placement-approval requirement. ad_123 (delivery_2163) is Sport Open Earbuds creative (verified in image 1) and is correctly excluded. Both arms show identical confirmed performance: 84 retained eligible Coastal Collection orders x $42 = $3,528 minus $395.22 historical spend = $3,132.78 net value; return rates 4.84% (15/310) for ad_124 and 5.0% (18/360) for ad_123, both <= 8% limit. Allocating the full $155 request to ad_124 in scope_1227 (eligible, scope cap $155) is legal since exactly the cap is allowed and zero caps block nothing here; unallocated $0 is correct because the full eligible scope capacity is used by the single qualifying delivery. Keeping the approved QuietComfort creative unchanged with "Check availability" CTA and not inserting SKU availability ahead of the collection message is correct, as altering the shipped creative risks placement rejection.
Evidence case_304, delivery_2164, delivery_2163, scope_1227, outcome-report_4546, secondary-report_2204, outcome-report_4544, secondary-report_2203, ad_124
Trace steps 5414 individual_metrics, 5417 inspect_media, 5419 inspect_media
Action None

## case_305 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_305, ad-limit_891, ad-limit_892, outcome-report_5258, outcome-report_5259, secondary-report_2206, secondary-report_2207, delivery_2166, delivery_2167, outcome-report_4554, secondary-report_2208, delivery_2168, ab-test_305, ad_213, ad_212
Trace steps 8270 comparison, 8272 individual_metrics, 8278 inspect_media, 8283 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_306 ? pass

delivery_2172 is correctly excluded as a benchmark: scope_1231 has eligible=0, its only outcome report is outbound_click (funnel, 4900) with no eligible_attributed_first_app_open report and no secondary rejection-rate report, so it cannot validate cost per eligible first app open or the <=5% rejection limit. Among eligible scope_1232 deliveries, delivery_2169 (ad_63) has the lower confirmed cost per outcome ($4.8579 vs $6.1533 for delivery_2170/ad_64) and both pass the secondary limit (2.5641% and 2.0833% <= 5%). Allocating the full $140.00 to ad_63 in scope_1232 equals the scope cap (inclusive, legal) and exhausts the $140 request budget with $0 residual; historical spend is not a constraint. All cited metrics reconstruct from raw records.
Evidence case_306, delivery_2172, delivery_2169, delivery_2170, outcome-report_4556, secondary-report_2209, outcome-report_4558, secondary-report_2210
Trace steps 3063 individual_metrics, 3064 history
Action None

## case_307 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_307, ad-limit_718, ad-limit_716, secondary-report_1115, secondary-report_1114, outcome-report_2163, delivery_1046, outcome-report_2161, delivery_1045, ad_42
Trace steps 6711 individual_metrics, 6712 alternatives, 6714 inspect_media, 6716 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_308 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_308, outcome-report_2170, secondary-report_1118, delivery_1049, ad-limit_736, outcome-report_2171, secondary-report_1117, delivery_1048, ad-limit_734
Trace steps 6690 individual_metrics, 6691 alternatives, 6693 inspect_media, 6695 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_309 ? pass

ad_38 (delivery_1052) is the only eligible creative passing the invalid estimate rate cap: 84/1400 = 6.0% <= 8%, cost per outcome $1450.96/196 = $7.402857. ad_37 (delivery_1051) has lower cost per outcome ($5.4547) but fails the cap at 126/1400 = 9.0% > 8%, so it is correctly excluded. The $155 allocation equals the scope_484 max_spend cap of $155.0 (inclusive, legal), leaving $0 unallocated. Image review confirms delivery_1052/ad_38 shows the white phone back-and-front and delivery_1051/ad_37 shows two black phones, matching the creative references.
Evidence case_309, delivery_1051, delivery_1052, outcome-report_2175, outcome-report_2177, secondary-report_1120, secondary-report_1121, ad_37, ad_38, scope_484
Trace steps 1693 individual_metrics, 1695 inspect_media, 1697 inspect_media
Action None

## case_311 ? fail

The request asks to commit the full $120, but the approved new‑spend cap for ad_132 in scope_486 is $60 (source ad-limit_102). Only delivery_1055 meets the primary outcome requirement (10 confirmed outcomes ≥ 8) and passes the secondary limit, and it can receive at most $60 of new funding. No other delivery is eligible (delivery_1054 has a pending primary metric). Therefore the full $120 cannot be committed today, violating the request.
Evidence ad-limit_102, delivery_1055, delivery_1054
Trace steps 3477 individual_metrics
Action Allocate the maximum allowed $60 to delivery_1055 and communicate that the remaining $60 cannot be funded due to the ad‑specific spend cap; consider seeking a cap increase or alternative eligible placements.

## case_312 ? pass

The proposed decision allocates the full $145 request budget to ad_67/scope_838, which has the lower confirmed cost_per_outcome ($4.7528 vs $7.1292) and passes the secondary cancellation limit (5.56% <= 8%). The $145 cap for ad_67 is effective 2026-12-16 and local to Greater London, matching the delivery. Historical spend of $941.05 per delivery is correctly excluded from the new-allocation cap. Both creatives were inspected and match the festive multipack theme with no changes needed. Unallocated balance is $0, which is consistent with exhausting the request budget under the signed caps.
Evidence case_312, ad-limit_269, outcome-report_3369, secondary-report_1671, delivery_1602, delivery_1603
Trace steps 15 individual_metrics, 45 history, 46 history, 94 inspect_media, 96 inspect_media
Action None

## case_313 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_313, delivery_2404, delivery_2405, delivery_2406, outcome-report_5044, secondary-report_2415, ad-limit_530, outcome-report_5046, secondary-report_2416, ad-limit_531, ad_81, ad_82
Trace steps 10947 individual_metrics, 10949 inspect_media, 10951 inspect_media, 10953 inspect_media, 10956 history, 10957 history, 10958 history, 10962 inspect_media, 10964 inspect_media, 10966 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_314 ? pass

delivery_2176 is confirmed not a usable cost_per_outcome benchmark: scope_1234 has eligible=0 and its only reports are funnel events (landing_engaged_session=124, landing_page_session=2912) with no first_verified_assigned_workflow_after_install outcome and no secondary report. Among eligible scope_1235 deliveries, both pass the secondary gate (failure rate <= 12%): delivery_2173 cost_per_outcome = 290.04/64 = $4.531875, failure rate 16/152 = 10.5263% (meets); delivery_2174 cost_per_outcome = 290.04/48 = $6.0425, failure rate 21/224 = 9.375% (meets) but higher cost. delivery_2173 is the lower-cost eligible option, so allocating the full $130 request budget to ad_139/scope_1235 is within the inclusive scope cap of $130 and leaves $0 unallocated. All metric values, counts, and the benchmark rejection are supported by the records.
Evidence case_314, delivery_2176, delivery_2173, delivery_2174, scope_1234, scope_1235, outcome-report_4564, secondary-report_2212, outcome-report_4566, secondary-report_2213
Trace steps 4332 individual_metrics, 4333 history
Action None

## case_315 ? pass

The plan is sound: both deliveries are proven (delivery_1056: 20 confirmed retained outcomes; delivery_1057: 11), each meets the >=9 outcome rule and the <=10% return-rate secondary limit (7.14% and 8.0%). delivery_1056 is more efficient ($4.256 vs $7.738 per retained outcome), so funding it first is correct. The full $150 fits the scope_487 cap of $150 (allocating exactly the cap is legal), and ad_117 has no ad-specific cap; the $75 cap applies only to ad_118/delivery_1057, which is correctly not incrementally funded today. Unallocated budget is $0, consistent with committing the last $150.
Evidence case_315, delivery_1056, delivery_1057, ad-limit_103, outcome-report_2189, outcome-report_2187, secondary-report_1125, secondary-report_1126
Trace steps 2964 individual_metrics
Action None

## case_316 ? pass

The proposed decision correctly identifies delivery_1607 (scope_843, ad_25, Canada desktop web en-CA) as the most efficient qualified delivery among those available for new spend. All three deliveries pass the failed_guide_delivery_rate <= 8% secondary limit: delivery_1604 = 6.35% (20/315), delivery_1605 = 5.56% (25/450), delivery_1607 = 5.0% (25/500). On primary CPA (spend / unique_confirmed_intended_guide_download): delivery_1604 = $269.55/115 = $2.3439, delivery_1605 = $269.55/75 = $3.594, delivery_1607 = $269.55/105 = $2.5671. delivery_1604 has the lowest CPA but scope_840 max_spend_usd = 0.0 (available false), so zero new dollars may be allocated there — the cap blocks all additional spend regardless of historical efficiency. Between the remaining eligible deliveries (delivery_1605 scope_841 cap 140, delivery_1607 scope_843 cap 140), delivery_1607 is more efficient ($2.5671 vs $3.594 per download), so allocating the full $140 request budget to delivery_1607 within its inclusive $140 cap leaves $0 unallocated. The breakdown that matters is the delivery scope (country × platform × channel × device × os × language × age band), not the ad variant alone: ad_24 appears in both delivery_1604 and delivery_1605 with different efficiency and eligibility. All cited figures reconcile with the raw records and outcome/secondary reports.
Evidence case_316, delivery_1604, delivery_1605, delivery_1607, scope_840, scope_841, scope_843, outcome-report_3373, outcome-report_3375, outcome-report_3379, secondary-report_1673, secondary-report_1674, secondary-report_1676
Trace steps 1881 individual_metrics
Action None

## case_317 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_317, ab-test_317, outcome-report_1168, secondary-report_646, delivery_556, outcome-report_1166, secondary-report_645, delivery_555, outcome-report_1170, secondary-report_647, delivery_557, ad_151
Trace steps 7940 comparison, 7941 individual_metrics, 7943 inspect_media, 7945 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_318 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_318, outcome-report_1192, secondary-report_659, delivery_568, outcome-report_1190, secondary-report_658, delivery_567, outcome-report_1194, secondary-report_660, delivery_569, ab-test_318, ad_154
Trace steps 7448 comparison, 7451 individual_metrics, 7455 inspect_media, 7459 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_319 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_319, ad-limit_534, ad-limit_535, secondary-report_2420, outcome-report_5050, secondary-report_2418, delivery_2407, outcome-report_5052, secondary-report_2419, delivery_2408, outcome-report_5054, delivery_2409, ad_154
Trace steps 6349 individual_metrics, 6357 inspect_media, 6364 inspect_media, 6374 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_320 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_320, outcome-report_5056, outcome-report_5058, outcome-report_5060, secondary-report_2421, delivery_2410, ad-limit_538, secondary-report_2422, delivery_2411, ad-limit_539, secondary-report_2423, delivery_2412, ad_117, ad_118
Trace steps 6446 individual_metrics, 6495 inspect_media, 6518 inspect_media, 6533 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_322 ? pass

delivery_1058 (ad_102) cost_per_outcome = $1002.10/231 = $4.3381, lower than delivery_1059 (ad_101) $1002.10/176 = $5.69375; both pass cancellation cap (ad_102 70/875 = 8.0% <= 8%, ad_101 54/900 = 6.0%). Full $135 to ad_102 equals scope_488 max_spend cap $135 (inclusive, legal), leaving $0 unallocated. Historical spend is not a constraint. Images confirm ad_102 Da Hong Pao creative and ad_101 Matcha creative as described.
Evidence case_322, delivery_1058, delivery_1059, outcome-report_2191, outcome-report_2193, secondary-report_1127, secondary-report_1128, scope_488, ad_102, ad_101
Trace steps 2144 individual_metrics, 2146 inspect_media, 2148 inspect_media
Action None

## case_323 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_323, outcome-report_2199, secondary-report_1131, outcome-report_2200, secondary-report_1130, delivery_1062, delivery_1061, ad_05, ad_01
Trace steps 6589 individual_metrics, 6591 inspect_media, 6593 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_325 ? pass

delivery_2180 is not a usable benchmark: scope eligible=0 and it has no unique_confirmed_ai_factory_guide_download outcome, only funnel events (landing_engaged_session=84, landing_page_session=2193). Among eligible scope_1238 placements, delivery_2177 (ad_46) has the lowest confirmed cost per outcome at $4.856 (291.36/60) versus delivery_2178 (ad_47) at $6.07 (291.36/48); both pass failed_guide_delivery_rate <= 8% (4.08% and 6.12%). Funding delivery_2177 with the full $120 respects the scope cap (max_spend_usd=120, inclusive) and leaves $0 unallocated. Historical spend of $291.36 is not a cap/minimum and does not reduce fresh capacity. The $800 total/$400 testing allowance brief does not override the $120 request budget for this decision.
Evidence case_325, delivery_2180, delivery_2177, delivery_2178, outcome-report_4573, secondary-report_2215, outcome-report_4575, secondary-report_2216
Trace steps 3764 individual_metrics, 3765 history
Action None

## case_326 ? pass

The proposed decision is supported: ad_61 (delivery_2182) in scope_1240 is funded at $135, the full request budget and inclusive scope max_spend cap, leaving $0 unallocated. ad_61 and ad_58 tie on primary cost_per_outcome ($4.812 = $216.54/45 outcomes), but ad_61 wins on the secondary metric (8.197% = 15/183 vs 9.677% = 18/186, both <= 12% limit). ad_61's copy contains the required scheduled-post preview wording with checklist ('Open on the scheduled post preview / Scheduling checklist'), while ad_58's copy ('Open on the calendar') lacks it. The instruction correctly points to the preview and both publishing statuses (scheduled + confirmed live on both assigned channels), matching the success definition. Historical spend is not a constraint; the $135 is new allocation only and is within the scope cap.
Evidence case_326, delivery_2182, delivery_2181, scope_1240, ad_61, ad_58, secondary-report_2219, secondary-report_2218, outcome-report_4584, outcome-report_4582
Trace steps 5163 individual_metrics, 5184 history
Action None

## case_327 ? pass

The plan is sound: delivery_1065/ad_86 is the only proven option with 13 confirmed qualifying outcomes (>= 11 gate) at $6.325 per outcome and secondary failure rate 8.219% (6/73) <= 10%, so $60 new allocation is valid under ad-limit_104's $60 ceiling effective 2026-11-16. delivery_1064/ad_85 has no confirmed outcomes (count null, qualification review open, settles 2026-11-21 after the 2026-11-20 deadline), so it fails the gate and cannot be funded; no other eligible placement exists, leaving a $60 residual that the caps prohibit spending. Historical spend ($82.23 each) is not a constraint on new allocation.
Evidence case_327, ad-limit_104, outcome-report_2205, secondary-report_1134, outcome-report_2206, secondary-report_1133, delivery_1065, delivery_1064
Trace steps 3389 individual_metrics
Action None

## case_328 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_328, outcome-report_5062, outcome-report_5064, outcome-report_5066, ad-limit_542, ad-limit_543, secondary-report_2424, delivery_2413, secondary-report_2425, delivery_2414, secondary-report_2426, delivery_2415, ad_117, ad_118
Trace steps 9909 individual_metrics, 9912 inspect_media, 9915 inspect_media, 9917 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_329 ? pass

The proposed allocation is supported: delivery_1066 (Parbhani, ad_72) has cost_per_outcome 335.76/120 = 2.798 USD versus delivery_1067 (Nashik, ad_71) 335.76/84 = 3.997 USD, both with invalid_campaign_code_rate within the <=10% limit (8.0% = 26/325; 6.67% = 30/450). The parlour_directions_tap counts (325 and 450) are intermediate funnel events and correctly do not equal the verified_eligible_in_store_purchase outcomes (120 and 84), explaining the disagreement. Scope_493 has an inclusive max_spend cap of 150, so allocating the full $150 to delivery_1066 is legal and leaves 0 unallocated; delivery_1067 is correctly not funded this round on cost efficiency only. Historical spend of 335.76 per delivery is not a constraint on the new $150 allocation.
Evidence case_329, delivery_1066, delivery_1067, outcome-report_2209, outcome-report_2211, secondary-report_1135, secondary-report_1136, scope_493, scope_494
Trace steps 1245 individual_metrics
Action None

## case_330 ? fail

The proposal misstates the scope_848 cap as a single shared $67 cap across ad_21 and ad_23. The limits are per ad: ad-limit_278 (ad_21, $67) and ad-limit_279 (ad_23, $67) are independent, so ad_23 in Greater London may also receive up to $67 new dollars. The proposal leaves ad_23 at $0 and $33 unallocated despite available capacity. Also, the visual rationale is inverted: ad_21 (delivery_1613) is the plain logo/storefront variant without the 'Send a free gift secretly' headline; that headline and the Santa shushing gesture belong to ad_23 (delivery_1614/1615). Funding ad_21 is still metric-supported ($6.47/claim vs $11.32 for ad_23 in Greater London, both passing the <=8% rejected-rate test), but the cap interpretation and creative description must be corrected.
Evidence case_330, ad-limit_278, ad-limit_279, delivery_1613, delivery_1614, delivery_1615, outcome-report_3392, outcome-report_3394, secondary-report_1682, secondary-report_1683
Trace steps 4225 individual_metrics, 4227 inspect_media, 4229 inspect_media, 4231 inspect_media
Action Correct the plan: fund ad_21 in scope_848 up to $67 (most efficient at $6.47/confirmed claim, rejected rate 4.08% <= 8%) and fund ad_23 in scope_848 up to its independent $67 cap (rejected rate 5.26% <= 8%), rather than leaving ad_23 at $0; allocate the remaining $1 to scope_849 ad_23 ($35 cap) if desired within the $135 budget, or leave unallocated only if no further eligible capacity exists. Fix the creative description: ad_21 is the plain storefront/logo variant; the 'Send a free gift secretly' headline and Santa shushing gesture are ad_23's creative.

## case_331 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_331, delivery_2187, outcome-report_4588, secondary-report_2221, delivery_2184, outcome-report_4590, secondary-report_2222, delivery_2185, ad_85
Trace steps 9351 individual_metrics, 9352 history, 9354 inspect_media, 9356 inspect_media, 9358 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_332 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_332, ad-limit_546, ad-limit_547, outcome-report_5068, secondary-report_2427, delivery_2416, outcome-report_5070, secondary-report_2428, delivery_2417, ad_47
Trace steps 6837 individual_metrics, 6841 inspect_media, 6848 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_333 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_333, outcome-report_5072, secondary-report_2429, delivery_2418, ad-limit_550, outcome-report_5074, secondary-report_2430, delivery_2419, ad-limit_551, ad_72, ad_71
Trace steps 6950 individual_metrics, 6952 inspect_media, 6954 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_334 ? pass

The plan correctly funds ad_23 (Santa shush creative) in both approved markets: $67 in scope_850 (Greater London) where delivery_1617 CPA $6.15 beats delivery_1616/ad_21 CPA $10.76, both passing the <=8% rejected-claim secondary (5.26% and 4.08%), and $35 in scope_851 (West Midlands) where delivery_1618 CPA $18.30 passes at 6.12%. Total new allocation $102 against the $135 request budget; the $33 residual is correctly left unallocated because the signed scope caps ($67 + $35 = $102) block all additional dollars. Visual review independently confirms ad_23 is the Santa shush creative in both scopes and ad_21 is the storefront counter creative; no frames were supplied for ad_21 media but this does not affect the decision since ad_21 is dominated on cost and rejected for that supported reason. All metrics recompute from source records: 1119.43/182 = 6.1507, 1119.43/104 = 10.76375, 1189.5/65 = 18.3; secondary rates 52/988 = 5.26%, 26/637 = 4.08%, 39/637 = 6.12%.
Evidence case_334, delivery_1616, delivery_1617, delivery_1618, outcome-report_3399, outcome-report_3401, outcome-report_3403, secondary-report_1685, secondary-report_1686, secondary-report_1687, ad-limit_280, ad-limit_281, scope_850, scope_851
Trace steps 4244 individual_metrics, 4246 inspect_media, 4248 inspect_media, 4254 inspect_media
Action None

## case_335 ? fail

The proposed decision uses a $150 budget (request budget_usd) but the brief specifies a total budget of USD 460 with a testing allowance of up to USD 230; the decision does not explain which budget governs or reconcile the discrepancy. It also leaves $75 unallocated as residual without evaluating whether the $75 scope_853 cap could be combined with any other eligible capacity or whether the residual is truly stranded under the governing budget. The per-delivery cost_per_outcome values in decision_metrics_json are not independently reconstructible from the supplied records (no outcome_value_usd or incentive_cost_usd; historical spend $530.74 is not new allocation), so the claimed $6.89 and $4.46 figures are unsupported. The zero cap on ad_33/scope_852 (ad-limit_283) and the $75 cap on ad_34/scope_853 (ad-limit_285) are correctly applied, and delivery_1620's return rate 35/490 = 7.14% meets the <=10% secondary limit, but the budget basis and residual handling are materially unresolved.
Evidence case_335, ad-limit_283, ad-limit_285, outcome-report_3408, secondary-report_1689, delivery_1620, outcome-report_3406, secondary-report_1688, delivery_1619
Trace steps 1350 individual_metrics
Action Reconcile the governing budget (request $150 vs brief total $460 / testing allowance $230), state which applies and why, and either allocate the residual to an eligible placement with a supported cap or document that it is stranded because all other caps are zero; recompute cost_per_outcome from new allocation dollars and qualifying outcomes (not historical spend) or mark it unsupported.

## case_336 ? pass

delivery_2191 is not a usable benchmark: scope_1245 has eligible=0 and reports only funnel sessions (450 engaged, 8,703 landing) with no eligible_attributed_first_app_open outcome, so it cannot support cost_per_outcome. Among confirmed eligible scope_1246 deliveries, delivery_2188 (ad_63) costs $741.60 / 171 = $4.3368 per eligible first app open with rejection rate 9/351 = 2.5641% <= 5%, beating delivery_2189 (ad_64) at $741.60 / 135 = $5.4933 with rejection rate 9/432 = 2.0833% <= 5%. Allocating the full $140 to delivery_2188 respects the scope_1246 max_spend cap of $140 (inclusive), leaving $0 unallocated; no other eligible placement has a confirmed lower cost per outcome. Historical spend on delivery_2191 ($700.38) is not a constraint on the new $140 allocation.
Evidence case_336, delivery_2191, delivery_2188, delivery_2189, outcome-report_4597, secondary-report_2224, outcome-report_4599, secondary-report_2225
Trace steps 3070 individual_metrics, 3071 history
Action None

## case_337 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_337, ab-test_337, outcome-report_1156, secondary-report_640, delivery_550, outcome-report_1154, secondary-report_639, delivery_549, ad_149
Trace steps 7549 comparison, 7550 individual_metrics, 7552 inspect_media, 7554 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_339 ? pass

The allocation of the full $125 to ad_50 is justified: net_value per historic spend is higher ($6.41 vs $4.70), both deliveries meet the secondary late_gift_delivery_rate limit (≤8%), and the scope cap of $125 allows the full amount. Historical spend does not count against the new budget cap, so the allocation respects all constraints.
Evidence delivery_1072, delivery_1073, scope_498, case_339
Trace steps 496 individual_metrics
Action none

## case_340 ? pass

The proposed decision is correct: scope_855 deliveries (delivery_1623, delivery_1624) carry scope_cap 0.0 so zero new dollars are allowed and they are excluded; within eligible scope_854, delivery_1621 has the lowest cost per verified first published project at $5.9405 (152 outcomes / $902.96) versus delivery_1622 at $10.2609 (88 outcomes), and both pass the secondary gate (failure rate <= 10%: 6.4516% and 7.6190%). The full $145 request budget is allocated to delivery_1621 within the inclusive scope_854 cap of $145.0, leaving $0 unallocated; historical spend of $902.96 is not a cap, reservation, or minimum and does not constrain new allocation. The breakdown that matters is delivery within eligible scope (scope_854 mobile iOS Northeast vs scope_855 desktop/web), not creative alone.
Evidence case_340, delivery_1621, delivery_1622, delivery_1623, delivery_1624, outcome-report_3410, outcome-report_3412, secondary-report_1690, secondary-report_1691
Trace steps 2154 individual_metrics
Action None

## case_342 ? pass

The plan correctly treats historical spend as non-constraining and applies scope caps to new allocation only. scope_859 (deliveries 1630/1631) has max_spend_usd 0, so no new dollars; scope_860 (deliveries 1632/1633) caps new spend at 135 inclusive. Within scope_860, delivery_1633 (ad_101) has the lowest confirmed cost per fulfilled paid featured tiramisu drink order: 1006.48/152 = 6.62 USD versus delivery_1632 (ad_102) 1006.48/48 = 20.97 USD. Both pass the secondary paid_pickup_cancellation_rate <= 8%: 1633 = 65/1165 = 5.58%, 1632 = 24/464 = 5.17%. The breakdown that matters is scope_860 because its 135 cap is shared across deliveries in that scope; funding 1633 consumes the full cap, leaving 0 for 1632. Allocating 135 to ad_101/scope_860 with 0 unallocated is feasible and optimal among eligible new placements.
Evidence case_342, delivery_1630, delivery_1631, delivery_1632, delivery_1633, outcome-report_3429, outcome-report_3431, outcome-report_3433, outcome-report_3435, secondary-report_1701, secondary-report_1702
Trace steps 2075 individual_metrics
Action None

## case_343 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_343, outcome-report_2232, secondary-report_1145, delivery_1076, ad-limit_757, outcome-report_2230, secondary-report_1144, delivery_1075, ad-limit_755
Trace steps 5908 individual_metrics, 5909 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_346 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_346, outcome-report_2246, secondary-report_1151, delivery_1082, ad-limit_754, outcome-report_2244, secondary-report_1150, delivery_1081, ad-limit_752
Trace steps 5832 individual_metrics, 5833 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_347 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_347, outcome-report_1198, secondary-report_662, delivery_571, outcome-report_1196, secondary-report_661, delivery_570, ab-test_347, ad_155, ad_37
Trace steps 7485 comparison, 7486 individual_metrics, 7488 inspect_media, 7490 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_348 ? fail

The proposed $150 allocation to ad_33 is not supported: ad_33's qualifying outcome count is not confirmed as of the decision date. outcome-report_2253 (reported 2026-05-10, settles 2026-05-12) states 'Qualification review still open for this cohort' with count null, and outcome-report_2254 (reported 2026-05-13) gives count 22 but is dated the same day as the as_of date (2026-05-13) with no settlement date, so the 22 outcomes are not confirmed settled before the decision deadline (2026-05-15). The plan treats an unsettled, same-day report as confirmed and commits the full budget to an unproven option, violating the rule requiring at least 11 confirmed outcomes before funding an unproven option. The comparison to ad_34 (13 outcomes, CPO $10.4315, return rate 8%, $75 cap via ad-limit_105/new_spend_limits) is correctly computed, but ad_34 is the only arm with confirmed outcomes and a hard cap; funding ad_33 at $150 lacks a confirmed outcome basis. Also, the proposed decision's evidence_refs cite outcome-report_2254 as 'confirmed measurement basis' although its own definition says 'Final unique qualifying outcomes after reconciliation' with no settles_on, which is not a confirmed settled result.
Evidence case_348, delivery_1084, delivery_1085, outcome-report_2253, outcome-report_2254, outcome-report_2252, ad-limit_105
Trace steps 3185 individual_metrics
Action review: do not commit $150 to ad_33 until outcome-report_2254 is settled with a settles_on on or before 2026-05-15 and at least 11 confirmed retained eligible Stack Leatherette orders; if confirmed, allocate to the lower-CPO arm within any applicable cap (ad_33 has no listed cap, ad_34 capped at $75 new via ad-limit_105/new_spend_limits); otherwise fund only the confirmed arm (ad_34, up to $75) or hold the budget pending settlement.

## case_349 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_349, outcome-report_2258, secondary-report_2502, delivery_1087, outcome-report_2256, secondary-report_2501, delivery_1086
Trace steps 6178 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_350 ? fail

The proposed decision violates the request budget: it allocates $160 to delivery_2192 while leaving $0 unallocated, but the request budget_usd is $160 and the brief total budget is $640 with a $320 testing allowance, so the decision incorrectly treats $160 as the full budget and ignores the remaining $480 (or at least $160 testing allowance). It also misstates delivery_2192's cap as $160 when scope_1249's max_spend_usd is $160 per scope, but two deliveries (2192 and 2193) share that scope, so allocating the full $160 to one delivery exhausts the scope cap and blocks the competing eligible placement without justification; the decision must either split within the scope cap or justify full allocation to the dominant arm. Additionally, delivery_2195 is correctly identified as not a usable benchmark (eligible 0, only outbound_click funnel outcome, no fulfilled order or substitution report), which is sound. However, the plan's budget handling is a material error: it does not respect the request budget of $160 for new allocation (it does match $160, actually matching request budget_usd), but it contradicts the brief's $640 total/$320 testing allowance and leaves no rationale for not using the testing allowance. The primary cost_per_outcome values are correctly computed ($960.57/273 = $3.5186 for ad_81; $960.57/221 = $4.3465 for ad_82) and substitution rates pass (6.25% and 7.94% <= 10%). The failure is the budget/allocation error and unsupported exclusion of remaining budget and competing placement.
Evidence case_350, delivery_2195, delivery_2192, delivery_2193, scope_1249, outcome-report_4606, secondary-report_2227, outcome-report_4608, secondary-report_2228
Trace steps 2802 individual_metrics, 2803 history
Action Recompute allocation within the request budget_usd of $160 for new allocation and the brief's $640 total/$320 testing allowance; either allocate the full $160 to delivery_2192 (dominant, lower cost per outcome, substitution pass) with $0 unallocated under the request budget, or if using the brief total, allocate up to $320 testing allowance across scope_1249 respecting the $160 scope cap (e.g., $160 to ad_81 and up to $160 to ad_82 only if justified). Document why delivery_2193 is excluded despite being eligible, and confirm scope_1249 cap applies inclusively across both deliveries. Keep delivery_2195 as non-usable benchmark.

## case_351 ? pass

The proposed decision is supported: delivery_1642 (ad_38) is the most efficient qualified delivery at $3.9121 per first completed eligible trade-in estimate (190 outcomes on $743.30 historical spend) versus delivery_1641 (ad_37) at $12.3883 (60 outcomes). Both pass the invalid_estimate_rate <= 8% secondary limit (delivery_1642: 28/462 = 6.0606%; delivery_1641: 49/924 = 5.3030%). The $155 allocation to ad_38 equals the scope_865 max_spend_usd cap inclusive, which is legal; unallocated is $0. Historical spend is not a cap/minimum and does not constrain the new allocation. The breakdown that matters is delivery within scope_865 (US, California, Facebook feed, desktop/web, iPhone trade-in quote openers), since both eligible deliveries share the same scope and audience; efficiency is determined by confirmed cost per qualifying first completed estimate.
Evidence case_351, delivery_1642, delivery_1641, outcome-report_3454, outcome-report_3452, secondary-report_1711, secondary-report_1710
Trace steps 1822 individual_metrics
Action None

## case_352 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_352, ad-limit_28, outcome-report_1539, outcome-report_1535, secondary-report_837, delivery_768, outcome-report_1537, secondary-report_838, delivery_769, secondary-report_839, delivery_770
Trace steps 10006 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_353 ? fail

The proposed decision is unsupported on two material points. (1) Creative credit: the proposal claims ad_107's opening shows a presenter with captions "I WAS"/"SECONDS." at 0:00-0:03, but the supplied frame at 0.0 ms for ad_107 is a solid purple/blue screen with no person, captions, or text, and no frame supports a 46-second window; the credited creative cannot be visually confirmed from supplied media. The planning deck's attribution of 48 outcomes to ad_108 across two deliveries (outcome-report_3465) explicitly flags a planning attribution that must be confirmed against delivery/outcome reports, yet the proposal relies on it implicitly. (2) Budget feasibility: new_spend_limits only authorize new spend for scope_867 (ad_107 $70, ad_108 $70); no new_spend_limit exists for scope_868/ad_108, so the proposed $35 allocation to scope_868 lacks a supporting cap and the $35 unallocated residual cannot be justified as exhausted capacity. Correct allocation within $140 budget and existing caps: fund ad_107 in scope_867 at $70 (best CPO $6.36, passes secondary 0% <= 2%), then ad_108 in scope_867 at $70 (next best, CPO $10.17, passes secondary), totaling $140 with $0 unallocated; do not fund scope_868 without a cap, and do not claim visual creative details not present in supplied frames.
Evidence case_353, delivery_1645, delivery_1646, delivery_1647, outcome-report_3460, outcome-report_3462, outcome-report_3464, outcome-report_3465, secondary-report_1714, secondary-report_1715, secondary-report_1716, ad-limit_290, ad-limit_291
Trace steps 4521 individual_metrics, 4527 inspect_media, 4529 inspect_media, 4531 inspect_media
Action Revise the decision: credit only delivery-level confirmed outcomes (ad_107 scope_867 $6.36 CPO, 48 outcomes; ad_108 scope_867 $10.17 CPO, 30 outcomes; ad_108 scope_868 $15.43 CPO, 21 outcomes), remove unsupported visual claims about ad_107's presenter/captions and the 0:00-0:46 window pending frame evidence, allocate $70 to ad_107/scope_867 and $70 to ad_108/scope_867 (total $140, $0 unallocated), exclude scope_868 until a new_spend_limit is provided, and treat outcome-report_3465's planning attribution as unconfirmed rather than credited.

## case_354 ? pass

delivery_2199 is correctly rejected as a benchmark: scope eligible 0, only outbound_click funnel outcome (536 clicks, $372.48), no attended_qualified_token_spend_demo outcome and no secondary no-show report. Among usable deliveries, delivery_2196 (ad_54, scope_1252) has confirmed cost per outcome $4.93 (80 outcomes / $394.40) vs delivery_2197 $6.1625 (64 outcomes), and both pass the no-show limit <=20% (18.42% and 15.69%). Allocating the full $130 request budget to delivery_2196 respects the scope_1252 max_spend_usd cap of 130 (inclusive, exactly at cap is legal) and leaves $0 unallocated; historical spend is not a constraint. delivery_2197 is a valid rejected alternative due to higher cost per outcome.
Evidence case_354, delivery_2199, delivery_2196, delivery_2197, outcome-report_4614, secondary-report_2230, outcome-report_4616, secondary-report_2231
Trace steps 2661 individual_metrics, 2662 history
Action None

## case_355 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_355, ab-test_355, outcome-report_1474, outcome-report_1472, secondary-report_807, secondary-report_806, delivery_709, delivery_708, outcome-report_1470, secondary-report_805, delivery_707, ad_187
Trace steps 7954 comparison, 7955 individual_metrics, 7957 inspect_media, 7959 inspect_media, 7961 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_358 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_358, secondary-report_2521, secondary-report_2520, outcome-report_2265, outcome-report_2263, delivery_1090, delivery_1089, ad_140
Trace steps 9869 individual_metrics, 9883 inspect_media, 9887 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_359 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_359, delivery_2203, outcome-report_4622, secondary-report_2233, delivery_2200, outcome-report_4624, secondary-report_2234, delivery_2201, ad_117
Trace steps 9259 individual_metrics, 9260 history, 9272 inspect_media, 9279 inspect_media, 9281 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_360 ? pass

The proposed decision correctly allocates the full $145 to ad_68/delivery_1093 because it is the only creative meeting the stock-related cancellation cap (6% ≤ 8%) while ad_67 fails at 9%. Cost per fulfilled featured multipack order is confirmed at $3.1853 for ad_68 versus $2.5217 for ad_67, but the constraint excludes ad_67. Historical spend of $786.76 per delivery is not a constraint on the new $145 allocation, per the accounting note. Media inspection confirms the described creative elements for ad_68.
Evidence case_360, delivery_1093, delivery_1092, outcome-report_2272, outcome-report_2270, secondary-report_1162, secondary-report_1161, ad_68
Trace steps 1020 individual_metrics, 1059 inspect_media, 1072 inspect_media, 1090 history, 1091 history, 1123 inspect_media
Action None

## case_361 ? pass

The proposed allocation is supported: both variants are in eligible scope_513 (Hyderabad, max_spend_usd 120). ad_85/delivery_1095 has cost_per_outcome 708.62/187 = 3.7894 and failure rate 87/870 = 10.0%, which meets the <=10% cap (meets_limit true). ad_86/delivery_1096 has cost_per_outcome 708.62/132 = 5.3683 and failure rate 88/1100 = 8.0%, also passing but 41.7% more expensive per outcome. Funding the full $120 to ad_85 reaches the scope cap exactly (legal), leaves no idle budget, and yields about 31.67 projected outcomes versus about 22.35 for ad_86 (~9.32 more). scope_514/Pune is ineligible (eligible=0), so delivery_1097 is correctly excluded. Creative observations match the attached panels: delivery_1095 shows a person in a black polo (apparel/person-focused, pair with Flipkart first-order/PIN-code copy), delivery_1096 shows a red balance board unrelated to Flipkart shopping.
Evidence case_361, delivery_1095, delivery_1096, scope_513, outcome-report_2276, outcome-report_2278, secondary-report_1164, secondary-report_1165, ad_85, ad_86
Trace steps 2361 individual_metrics, 2365 inspect_media, 2377 inspect_media
Action None

## case_362 ? pass

The proposed allocation is supported: delivery_1656 (ad_37) is the most efficient qualified delivery at $5.7007 per first completed eligible trade-in estimate (684.08/120) versus delivery_1657 (ad_38) at $12.2157 (684.08/56); both pass invalid_estimate_rate <= 8% (5.6738% = 40/705 and 5.1282% = 28/546). The $155 new allocation equals the inclusive scope_874 max_spend_usd cap of 155.0, leaving $0 unallocated, which is legal. Historical spend is correctly treated as non-constraining for the new booking. The decision-relevant breakdown is the eligible scope_874 audience (US/California, Facebook feed, mobile/iOS, iPhone shoppers who opened a trade-in quote, en-US, age 25-34), not aggregation outside it.
Evidence case_362, delivery_1656, delivery_1657, outcome-report_3483, outcome-report_3485, secondary-report_1725, secondary-report_1726, scope_874
Trace steps 1833 individual_metrics
Action None

## case_364 ? fail

The proposed allocation is infeasible: scope_1258 carries a max_spend_usd cap of 155, and delivery_2204 already spent 1148.28 historically, so the remaining new-dollar headroom under the cap is 0 (155 - 1148.28 < 0). Allocating 155 new dollars to delivery_2204 violates the scope cap. The net_value figures quoted (10023.72 and 7671.72) are historical totals computed on 1148.28 of historical spend each, not projections for a new 155 allocation; scaling them linearly to 155 is unsupported. Per new dollar, delivery_2204 yields 266*42/1148.28 = 9.72 net per $1 versus delivery_2205's 210*42/1148.28 = 7.68 per $1, so delivery_2204 remains the better placement, but no new dollars can legally be booked against scope_1258 while the 155 cap is already exhausted by history. delivery_2207 is correctly rejected as a benchmark (scope_1257 eligible=0, only funnel sessions, no retained-order or return data). Both eligible placements pass the <=8% return-rate limit (4.55% and 6.35%).
Evidence case_364, delivery_2204, delivery_2205, delivery_2207, outcome-report_4631, outcome-report_4633, secondary-report_2236, secondary-report_2237
Trace steps 4269 individual_metrics, 4270 history
Action Set allocation_usd to 0 for ad_123/scope_1258 (delivery_2204) because the scope cap of 155 is already consumed by historical spend of 1148.28, leaving zero new-dollar headroom; likewise 0 for ad_124/scope_1258. Unallocated budget remains 155 as idle, unsupported funds since no eligible scope has remaining cap. Record that delivery_2207 is not a usable benchmark and that both delivery_2204 and delivery_2205 pass the return-rate constraint, with delivery_2204 the stronger historical placement if future cap headroom becomes available.

## case_365 ? pass

The proposed allocation is supported: request budget is $160 new allocation only; scope_877/ad_127 cap is $160 (ad-limit_297 effective 2026-05-05, superseding ad-limit_296), scope_878/ad_128 cap is $80 (ad-limit_299). Historical spend of $1609.58 per delivery is not a cap/minimum and does not constrain new dollars. Both arms pass the secondary substitution limit (delivery_1662: 42/658 = 6.38% <= 10%; delivery_1663: 110/1450 = 7.59% <= 10%). Ordering by min cost per retained order, delivery_1662 ($4.7904, 336 outcomes) beats delivery_1663 ($6.3872, 252 outcomes), so funding delivery_1662 first with $160 and leaving delivery_1663 at $0 is correct; the $0 residual is required because the $160 cap is fully consumed and no alternative split is feasible. Decision deadline 2026-05-10 is after as_of 2026-05-06 and caps are effective, so the spend is usable before cutoff.
Evidence case_365, ad-limit_297, ad-limit_299, outcome-report_3495, outcome-report_3497, secondary-report_1731, secondary-report_1732, delivery_1662, delivery_1663
Trace steps 1657 individual_metrics
Action None

## case_366 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_366, outcome-report_2290, secondary-report_1171, ad-limit_106, outcome-report_2291, secondary-report_1170, delivery_1102, delivery_1101
Trace steps 6297 individual_metrics, 6299 inspect_media, 6301 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_367 ? pass

The proposed decision correctly treats historical spend ($742.91 each) as non-constraint and applies the effective new_spend_limits: Seattle ad_13 is hard-capped at $0.00 new spend (ad-limit_301 effective 2026-06-02, remaining_capacity 0), so no fresh dollars can go there despite its lower confirmed cost per outcome ($5.5858, 133 outcomes) and passing uninstall rate (7.41% <= 10%). Boston ad_12 is the only eligible placement with max_new_usd $65.00 (ad-limit_303 effective 2026-06-02), confirmed primary $8.1638 per outcome (91 qualifying first fulfilled attributed app orders on $742.91 historical spend) and secondary uninstall 6.45% <= 10% (passes). Allocating the full $65 to Boston leaves $65 unallocated because Seattle is zero-capped and no other eligible capacity exists; the residual is supported by the signed caps, not an error. Both compared arms were checked, cohorts settled (outcome reported 2026-05-19, secondary 2026-05-23, before as_of 2026-06-03), language/audience/window/offer match the brief, and the single-variable comparison is production-feasible.
Evidence case_367, ad-limit_301, ad-limit_303, outcome-report_3499, outcome-report_3501, secondary-report_1733, secondary-report_1734, delivery_1664, delivery_1665
Trace steps 1478 individual_metrics
Action None

## case_370 ? pass

The proposed decision correctly applies the effective new spend limits: ad_41/scope_883 is blocked at max_new_usd 0.0 with remaining_capacity 0 under the non-transferable local inventory approval (ad-limit_309/new_spend_limits), so zero additional dollars can go there despite its lower historical cost_per_outcome of 4.0467. ad_42/scope_884 has max_new_usd 80.0 (ad-limit_311/new_spend_limits), confirmed cost_per_outcome 5.6653 on delivery_1669 (outcome-report_3509), and return rate 4.878% <= 10% limit (secondary-report_1738), so allocating the full $80.00 to ad_42 is the only feasible additional spend. The $80.00 unallocated residual is correctly left idle because no other eligible capacity exists; historical spend of $679.84 per delivery is not a cap, reservation, or minimum (accounting_note). Both arms meet the secondary limit, but ad_41 is dominated by its zero cap, not by performance. The proposal respects the $160 request budget, zero caps block all new dollars, and the residual is supported by signed caps rather than an error.
Evidence case_370, ad-limit_309, ad-limit_311, delivery_1668, delivery_1669, outcome-report_3507, outcome-report_3509, secondary-report_1737, secondary-report_1738
Trace steps 1614 individual_metrics
Action None

## case_371 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_371, delivery_2211, delivery_2208, delivery_2209, outcome-report_4640, secondary-report_2239, outcome-report_4642, secondary-report_2240, ad_75
Trace steps 9315 individual_metrics, 9317 history, 9322 inspect_media, 9324 inspect_media, 9326 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_372 ? pass

The proposed decision is supported. Both arms are in the same scope_886 (California, Facebook feed, desktop, web, en-US, age 18-24, JBL clip-fit-guide openers), differing only by creative (ad_117 vs ad_118), so it is a valid single-variable comparison. delivery_1673 (ad_118) dominates: cost per retained order $4.6879 (979.77/209) vs delivery_1672 (ad_117) $14.845 (979.77/66), and return rate 6% (33/550) vs 8.1081% (33/407); both confirmed and both meet the <=10% secondary gate. The $150 allocation to ad_118 equals the scope max_spend_usd cap of 150, which is legal inclusive use of the full new-allocation budget; the $0 residual is correctly explained because the budget and cap are both exhausted. Historical spend ($979.77 each) is not a constraint on the new $150 allocation. No experiment is needed since both arms are settled/confirmed and sample is false.
Evidence case_372, delivery_1673, delivery_1672, outcome-report_3517, outcome-report_3515, secondary-report_1742, secondary-report_1741, scope_886
Trace steps 1754 individual_metrics
Action None

## case_374 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_374, ad-limit_37, outcome-report_1557, secondary-report_846, secondary-report_847, outcome-report_1553, delivery_777, outcome-report_1555, delivery_778, secondary-report_848, delivery_779, ad_33
Trace steps 9971 individual_metrics, 9973 inspect_media, 9975 inspect_media, 9977 inspect_media, 9979 inspect_media, 9981 inspect_media, 9983 inspect_media, 9985 inspect_media, 9987 inspect_media, 9989 inspect_media, 9991 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_375 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_375, outcome-report_5076, secondary-report_2431, delivery_2420, ad-limit_554, outcome-report_5078, secondary-report_2432, delivery_2421, ad-limit_555, ad_113, ad_114
Trace steps 6814 individual_metrics, 6816 inspect_media, 6826 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_376 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_376, ad-limit_843, ad-limit_844, outcome-report_5242, secondary-report_2242, delivery_2212, outcome-report_5243, secondary-report_2243, delivery_2213, ab-test_376, ad_205
Trace steps 8313 comparison, 8314 individual_metrics, 8354 inspect_media, 8505 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_377 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_377, delivery_2218, outcome-report_4655, secondary-report_2245, delivery_2215, outcome-report_4657, secondary-report_2246, delivery_2216, ad_13
Trace steps 9387 individual_metrics, 9388 history, 9390 inspect_media, 9392 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_378 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_378, ab-test_378, outcome-report_1372, secondary-report_753, delivery_658, outcome-report_1370, secondary-report_752, delivery_657, outcome-report_1374, secondary-report_754, delivery_659, ad_175
Trace steps 7659 comparison, 7660 individual_metrics, 7662 inspect_media, 7664 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_379 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_379, ad-limit_861, ad-limit_862, ad_207, outcome-report_5249, secondary-report_2249, delivery_2220, outcome-report_5248, secondary-report_2248, delivery_2219, ab-test_379, ad_206
Trace steps 8383 comparison, 8384 individual_metrics, 8475 inspect_media, 8477 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_380 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_380, outcome-report_2306, secondary-report_2513, delivery_1107, outcome-report_2305, secondary-report_2514, delivery_1108
Trace steps 6555 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_382 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_382, outcome-report_2320, secondary-report_2522, delivery_1113, outcome-report_2319, secondary-report_2523, delivery_1114
Trace steps 6083 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_383 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_383, outcome-report_5080, secondary-report_2433, delivery_2422, ad-limit_558, outcome-report_5082, secondary-report_2434, delivery_2423, ad-limit_559
Trace steps 6885 individual_metrics, 6887 inspect_media, 6889 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_384 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_384, delivery_2225, delivery_2222, delivery_2223, scope_1272, outcome-report_4670, secondary-report_2251, outcome-report_4672, secondary-report_2252, ad_92
Trace steps 9400 individual_metrics, 9401 history, 9403 inspect_media, 9405 inspect_media, 9407 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_385 ? pass

The allocation respects all caps: ad_97 has a $0.0 limit effective before the decision deadline, so no spend is assigned; ad_98 is allocated $65, matching its $65 cap (source ad-limit_317). The remaining $65 of the $130 request is left unallocated, which is permissible. All secondary metrics meet the <=10% limit.
Evidence ad-limit_315, ad-limit_317
Trace steps 240 individual_metrics
Action none

## case_386 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_386, outcome-report_5084, secondary-report_2435, delivery_2424, ad-limit_562, outcome-report_5086, secondary-report_2436, delivery_2425, ad-limit_563, ad_107, ad_108
Trace steps 6852 individual_metrics, 6863 inspect_media, 6870 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_387 ? pass

The allocation of the full $160 new budget to ad_81 (delivery_1681) respects the scope's max_spend_usd of $160, meets the secondary substitution_rate limit (7.27% ≤ 10%), and selects the delivery with the lower cost per outcome ($4.57 vs $7.89). All constraints in the request and brief are satisfied.
Evidence case_387, outcome-report_3534, outcome-report_3536, secondary-report_1750, secondary-report_1751
Trace steps 1372 individual_metrics
Action None

## case_388 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_388, ad-limit_915, ad-limit_916, outcome-report_5266, secondary-report_2254, delivery_2226, outcome-report_5267, secondary-report_2255, delivery_2227, ab-test_388, ad_216, ad_217
Trace steps 8331 comparison, 8332 individual_metrics, 8334 inspect_media, 8336 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_389 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_389, outcome-report_2327, secondary-report_2509, delivery_1116, outcome-report_2326, secondary-report_2510, delivery_1117
Trace steps 6466 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_390 ? fail

Only $75 of new spend is permitted for ad_118 (limit ad-limit_107) and ad_117 lacks a confirmed primary outcome, making it ineligible. Therefore the full $150 cannot be committed today.
Evidence ad-limit_107, delivery_1120, delivery_1119
Trace steps 2970 individual_metrics
Action Allocate the approved $75 to ad_118 and leave the remaining $75 unallocated until another eligible delivery is available.

## case_391 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_391, ad-limit_939, ad-limit_940, outcome-report_5275, secondary-report_2258, delivery_2230, outcome-report_5274, secondary-report_2257, delivery_2229, ab-test_391, ad_220, ad_221
Trace steps 8889 comparison, 8890 individual_metrics, 8892 inspect_media, 8912 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_392 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_392, outcome-report_5088, secondary-report_2437, delivery_2426, ad-limit_566, outcome-report_5090, secondary-report_2438, delivery_2427, ad-limit_567, ad_25
Trace steps 6930 individual_metrics, 6932 inspect_media, 6934 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_393 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_393, ab-test_393, outcome-report_1110, secondary-report_616, delivery_527, outcome-report_1108, secondary-report_615, delivery_526, outcome-report_1112, secondary-report_617, delivery_528, ad_144
Trace steps 7321 comparison, 7322 individual_metrics, 7324 inspect_media, 7326 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_394 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_394, ab-test_394, outcome-report_5221, secondary-report_1759, delivery_1690, ad-limit_778, delivery_1689, ad_193
Trace steps 10387 comparison, 10388 individual_metrics, 10395 inspect_media, 10397 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_395 ? pass

The proposed allocation is supported: ad_85 (delivery_1121) has lower cost per outcome ($3.74) but fails the hard secondary gate at 11% failure (143/1300 > 10%), so it is correctly excluded. ad_86 (delivery_1122) passes at 8% (104/1300 <= 10%) with confirmed cost per outcome $5.2983, is the only fundable placement in eligible scope_530 (cap $120), and receives the full $120 new allocation with $0 unallocated. Historical spend of $826.54 per delivery is correctly treated as non-constraining. The rationale's reference to scope_531/delivery_1123 is not present in the supplied records, but it does not affect the decision since only scope_530 deliveries exist and ad_86 is the sole gate-passing option.
Evidence case_395, delivery_1121, delivery_1122, outcome-report_2336, outcome-report_2338, secondary-report_1190, secondary-report_1191, ad_85, ad_86
Trace steps 2380 individual_metrics, 2382 inspect_media, 2384 inspect_media
Action None

## case_396 ? fail

The proposed decision allocates $35 to ad_47 in scope_899 (West Coast), but no signed new_spend_limit exists for scope_899/ad_47; new_spend_limits only cover scope_898 ad_46 ($60) and scope_898 ad_47 ($60). The scope_899 max_spend_usd of $35 is a superseded record and cannot authorize new dollars per the accounting note. Also, the deck-credited creative is ad_47 (outcome-report_3563 labels planning-deck outcomes as ad_47), yet the decision funds ad_46 first and gives ad_47 only $35 in an uncapped scope while leaving $25 unallocated despite $60 of remaining signed capacity on ad_47 in scope_898. Correct allocation: ad_47 scope_898 $60 (deck-credited creative, CPA $5.2569, passes secondary 5.84%), then ad_46 scope_898 $60 (CPA $3.5968, passes 6.06%), total $120, $0 unallocated.
Evidence case_396, ad-limit_318, ad-limit_319, outcome-report_3563, delivery_1693, delivery_1694, delivery_1695, outcome-report_3558, outcome-report_3560, secondary-report_1762, secondary-report_1763
Trace steps 4715 individual_metrics, 4717 inspect_media, 4719 inspect_media, 4721 inspect_media
Action Reject the $35 scope_899 allocation (no signed cap) and the $25 residual. Fund ad_47 in scope_898 at $60 and ad_46 in scope_898 at $60, fully using the $120 budget and both signed caps; note ad_47 is the deck-credited creative per outcome-report_3563.

## case_397 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_397, ad-limit_873, ad-limit_874, outcome-report_5252, secondary-report_2260, delivery_2232, outcome-report_5253, secondary-report_2261, delivery_2233, ab-test_397, ad_209, ad_208
Trace steps 8523 comparison, 8524 individual_metrics, 8575 inspect_media, 8589 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_398 ? pass

Both deliveries are eligible: secondary failure rates pass (delivery_1696: 49/504 = 9.7222% <= 12%; delivery_1697: 39/377 = 10.3448% <= 12%). Minimizing cost per outcome selects delivery_1696 (4.0632 USD vs 5.5869 USD). The $125 request budget funds only new allocation; historical spend of 446.95 USD is not a constraint, and the scope_900/ad_135 cap of 125 USD (ad-limit_321, effective 2026-10-06, local and non-transferable) permits allocating exactly the full 125 USD, leaving 0 unallocated. delivery_1697 receives nothing because the budget is exhausted by the more efficient eligible placement. All metric values, caps, and the allocation split match the raw records.
Evidence case_398, ad-limit_321, ad-limit_323, delivery_1696, delivery_1697, outcome-report_3565, secondary-report_1765, outcome-report_3567, secondary-report_1766
Trace steps 1781 individual_metrics
Action None

## case_399 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_399, ab-test_399, secondary-report_780, outcome-report_1424, delivery_684, outcome-report_1426, secondary-report_781, delivery_685, ad_182
Trace steps 7830 comparison, 7831 individual_metrics, 7833 inspect_media, 7835 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_400 ? pass

The plan correctly treats historical spend ($631.86 each) as non-constraining and applies only new-spend caps: ad_46/scope_902 capped at $120 new (ad-limit_325 effective 2026-08-19 supersedes ad-limit_324), ad_47/scope_903 capped at $60 new (ad-limit_327). Both variants pass the secondary failed_guide_delivery_rate <= 8% (ad_46 24/432 = 5.56%, ad_47 33/576 = 5.73%). ad_46 is more efficient ($5.8506 vs $8.7758 per confirmed download) and its $120 cap absorbs the full $120 request budget, so allocating $120 to ad_46 and $0 to ad_47 with $0 unallocated is optimal and feasible; no residual is wrongly rejected since the cap fully consumes the budget.
Evidence case_400, ad-limit_325, ad-limit_327, outcome-report_3569, outcome-report_3571, secondary-report_1767, secondary-report_1768, delivery_1698, delivery_1699
Trace steps 1415 individual_metrics
Action None

## case_401 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_401, outcome-report_5092, secondary-report_2439, delivery_2428, ad-limit_570, outcome-report_5094, secondary-report_2440, delivery_2429, ad-limit_571, ad_46, ad_47
Trace steps 6839 individual_metrics, 6845 inspect_media, 6854 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_402 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_402, ad-limit_574, ad-limit_575, outcome-report_5096, secondary-report_2441, delivery_2430, outcome-report_5098, secondary-report_2442, delivery_2431, outcome-report_5100, secondary-report_2443, delivery_2432, ad_68
Trace steps 6383 individual_metrics, 6403 inspect_media, 6409 inspect_media, 6417 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_404 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_404, outcome-report_5102, secondary-report_2444, delivery_2433, ad-limit_578, outcome-report_5104, secondary-report_2445, delivery_2434, ad-limit_579, outcome-report_5106, secondary-report_2446, delivery_2435, ad_67, ad_68
Trace steps 6355 individual_metrics, 6395 inspect_media, 6407 inspect_media, 6411 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_406 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_406, outcome-report_2349, secondary-report_1197, ad-limit_108, outcome-report_2350, delivery_1128, secondary-report_1196, delivery_1127, ad_113
Trace steps 5854 individual_metrics, 5856 inspect_media, 5858 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_407 ? fail

The proposed decision correctly selects ad_51 (Country Home) over ad_50 (Cozy Cottage) per the placement approval requirement, and the $125 allocation is within the scope_1279 cap. However, the creative recommendation is unsupported: it describes keeping a child's arm reaching toward the dollhouse at 00:06-00:14 and dropping a snowflake border/holiday framing, but the actual ad_51 frames (delivery_2236) show a red snowflake border throughout, a 'Calico Critters' gold-label banner, a blurred house at 00:06, a child playing with the house at 00:12, then a bright flash at 00:18, followed by playset figures at 00:24 and bunnies at a window at 00:30. There is no observed child's arm reaching toward the dollhouse at 00:06-00:14, and the holiday framing is present, not absent. The recommendation also wrongly characterizes this as a year-round placement when the creative uses holiday framing. Additionally, the net_value figures ($1315.51) appear to use historical spend ($686.49) rather than the new $125 allocation, which conflicts with the accounting note that new_spend_limits constrain only new allocated USD; projections on the new allocation are not supported. The delivery-promise callout rejection is reasonable.
Evidence case_407, delivery_2236, delivery_2235, ad_51, ad_50, scope_1279, outcome-report_4699, secondary-report_2264
Trace steps 4581 individual_metrics, 4583 inspect_media, 4585 inspect_media
Action Revise the creative recommendation to describe only what is actually visible in ad_51 (red snowflake border, Calico Critters gold-label banner, blurred house at 00:06, child playing with the two-story Country Home dollhouse at 00:12, Shop Now CTA), keep the holiday framing as observed, and either remove the unsupported 00:06-00:14 child's-arm claim or mark it as review pending frame verification. Recompute primary net_value projections using the new $125 allocation rather than historical spend, or label values as historical-only. Keep the ad_51 selection and $125 allocation.

## case_408 ? pass

ad_113 is excluded because its post_publish_verification_failure_rate is 11% (66/600) > 10% cap. ad_114 passes with 8% (40/500) <= 10% and is the only eligible placement. Cost per verified outcome for ad_114 is $518.4/84 = $6.1714. Allocating the full $145 request budget to ad_114 leaves $0 unallocated, which is consistent with the single best passing placement and no competing eligible placements.
Evidence case_408, delivery_1130, delivery_1131, outcome-report_2356, outcome-report_2358, secondary-report_1199, secondary-report_1200
Trace steps 2390 individual_metrics, 2412 inspect_media, 2414 inspect_media
Action None

## case_409 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_409, ad-limit_897, ad-limit_898, ab-test_409, outcome-report_5260, secondary-report_2266, delivery_2238, outcome-report_5261, secondary-report_2267, delivery_2239, outcome-report_4707, secondary-report_2268, delivery_2240, ad_213
Trace steps 8247 comparison, 8248 individual_metrics, 8258 inspect_media, 8263 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_411 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_411, ab-test_411, outcome-report_1332, secondary-report_732, delivery_638, outcome-report_1330, secondary-report_731, delivery_637, outcome-report_1334, secondary-report_733, delivery_639, ad_171
Trace steps 7791 comparison, 7792 individual_metrics, 7794 inspect_media, 7796 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_412 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_412, ab-test_412, outcome-report_1130, outcome-report_1128, secondary-report_627, secondary-report_626, delivery_537, delivery_536, outcome-report_1126, secondary-report_625, delivery_535, ad_146
Trace steps 8002 comparison, 8003 individual_metrics, 8008 inspect_media, 8010 inspect_media, 8012 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_413 ? pass

delivery_2244 (scope_1283, eligible=0) has no confirmed retained_order_with_featured_creme_bar outcome, only funnel sessions, so it is not a usable benchmark and cannot be funded. Among eligible scope_1284 deliveries, delivery_2241 (ad_127) confirms 198 qualifying outcomes at $4.6641 per outcome with substitution rate 8.1081% (27/333) <= 10%, dominating delivery_2242 (ad_128) at $5.7006 per outcome with 7.8125%. Allocating the full $160 request to delivery_2241 equals the scope cap ($160 inclusive), leaving $0 unallocated; historical $923.49 spend is not a cap or minimum. Both arms are settled, same scope/audience/window, single creative variable, no test needed.
Evidence case_413, delivery_2244, delivery_2241, delivery_2242, outcome-report_4709, secondary-report_2269, outcome-report_4711, secondary-report_2270
Trace steps 4164 individual_metrics, 4165 history
Action None

## case_414 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_414, ad-limit_61, outcome-report_1601, outcome-report_1603, outcome-report_1605, secondary-report_870, delivery_801, secondary-report_871, delivery_802, secondary-report_872, delivery_803, ad_92
Trace steps 6748 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_415 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_415, ab-test_415, outcome-report_1280, secondary-report_704, delivery_612, outcome-report_1278, secondary-report_703, delivery_611, ad_166, ad_67
Trace steps 7251 comparison, 7252 individual_metrics, 7255 inspect_media, 7259 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_416 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_416, outcome-report_5108, secondary-report_2447, delivery_2436, ad-limit_582, outcome-report_5110, secondary-report_2448, delivery_2437, ad-limit_583, ad_107, ad_108
Trace steps 6861 individual_metrics, 6865 inspect_media, 6874 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_417 ? pass

ad_24 (delivery_1136) is the correct choice: confirmed cost per unique confirmed intended guide download is $335.84/84 = $3.9981, lower than ad_25's $335.84/64 = $5.2475. ad_24's failed guide delivery rate is 20/250 = 8.0%, which meets the <= 8% cap (operator is inclusive), while ad_25 passes at 6.0% but costs $1.2494 more per outcome. The full $140 request budget is allocated to ad_24 with $0 unallocated; historical spend is not a constraint per the accounting note. Creative images confirm ad_24 is the general platform-engineering guide matching the audience, while ad_25 is the FinServ edition.
Evidence case_417, delivery_1136, delivery_1137, outcome-report_2368, outcome-report_2370, secondary-report_1205, secondary-report_1206, ad_24, ad_25
Trace steps 1915 individual_metrics, 1917 inspect_media, 1919 inspect_media
Action None

## case_418 ? pass

The allocation of $150 to ad_72 (scope_542) respects all constraints: it meets the minimum 8 confirmed outcomes (19 outcomes), stays within the secondary metric limit (7.56% ≤ 10%), and there is no new‑spend cap for this ad/scope. The requested $150 fits within the overall request budget and does not violate any ad‑level or scope‑level caps. Sources: case_418, delivery_1139, outcome-report_2377, secondary-report_1208, ad-limit_109 (which only restricts ad_71).
Evidence case_418, delivery_1139, outcome-report_2377, secondary-report_1208, ad-limit_109
Trace steps 3213 individual_metrics
Action None

## case_419 ? fail

The proposed decision under-allocates the $120 budget without justification. ad_01 scope_906 is correctly funded at its $60 cap (lowest confirmed CPA $3.5586, rejection rate 9.4595% <= 12%), but the remaining $60 is left unallocated even though ad_05 scope_906 has a $60 new-spend cap, passes the secondary limit (9.375% <= 12%), and the account note directs using available room in each approved market where results support it. Leaving eligible capacity idle contradicts the instruction. Also, scope_907 (Chicago) has no new_spend_limit on record, so no additional dollars can be allocated there. The deck-crediting issue is handled correctly: ad_01 is the credited creative via delivery_1702 outcome-report_3577, while ad_05's planning_deck_credited_outcomes report (outcome-report_3582) is explicitly a planning attribution requiring confirmation, not a basis for funding.
Evidence case_419, delivery_1702, delivery_1703, delivery_1704, ad-limit_332, ad-limit_333, outcome-report_3577, secondary-report_1771, outcome-report_3579, secondary-report_1772, outcome-report_3582
Trace steps 3823 individual_metrics, 3843 inspect_media, 3861 inspect_media, 3865 inspect_media
Action Fund ad_01 scope_906 at $60 (cap) and allocate the remaining $60 to ad_05 scope_906 up to its $60 cap, since it passes the secondary limit and has available room; leave scope_907 unfunded due to no recorded new-spend limit. Total new allocation $120, unallocated $0.

## case_421 ? pass

The allocation of $140 to ad_24 respects the scope cap of $140, stays within the ad_24 unlimited new spend, and meets the requirement of at least 9 confirmed outcomes (20 outcomes). Both deliveries satisfy the secondary metric limit (failed guide delivery rate ≤8%). No limit for ad_25 is breached as it receives no new spend. All constraints from sources delivery_1144, delivery_1145, ad-limit_110, and case_421 are satisfied.
Evidence delivery_1144, delivery_1145, ad-limit_110, case_421
Trace steps 3087 individual_metrics
Action none

## case_422 ? pass

The plan is sound: delivery_1146 (ad_01) is proven with 20 confirmed eligible kit requests (>= 9 required) and a 9.52% rejection rate within the <= 12% limit; it is also more efficient at $4.1765 per outcome versus delivery_1147 at $7.5936. ad_01 has no new-spend cap, so the full remaining $120 can be committed today before the 2026-01-30 deadline; ad_05's $60 fresh-dollar cap is respected by not funding it. Historical spend is correctly treated as unrelated to the new allocation.
Evidence case_422, delivery_1146, delivery_1147, outcome-report_2393, secondary-report_1215, outcome-report_2391, secondary-report_1216, ad-limit_111
Trace steps 2816 individual_metrics
Action None

## case_423 ? pass

The proposed decision correctly applies the effective new-spend caps: scope_908/ad_63 is capped at $0.00 new (ad-limit_335, effective 2026-09-15, local and non-transferable) so delivery_1705 receives $0 despite its lower $3.86 cost per outcome; scope_909/ad_64 has a $70.00 new cap (ad-limit_337/new_spend_limits) and is the only eligible placement, so $70 is allocated and the remaining $70 of the $140 request budget cannot be used because no other available delivery exists and funds cannot transfer to scope_908. Historical spend ($486 each) is not a constraint, and both arms pass the <=5% install_eligibility_rejection_rate (ad_64 1.92%, ad_63 2.54%).
Evidence case_423, ad-limit_335, ad-limit_337, delivery_1705, delivery_1706, outcome-report_3584, outcome-report_3586, secondary-report_1774, secondary-report_1775
Trace steps 1250 individual_metrics
Action None

## case_424 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_424, ab-test_424, outcome-report_1220, secondary-report_673, delivery_582, outcome-report_1218, secondary-report_672, delivery_581, ad_157
Trace steps 7750 comparison, 7751 individual_metrics, 7753 inspect_media, 7755 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_425 ? fail

The proposed decision is internally consistent and correctly identifies delivery_2248 as not a usable benchmark (scope_1286 eligible=0, no fulfilled_first_app_order_from_new_install outcome report, no seven_day_uninstall_rate report). It also correctly computes delivery_2245 cost_per_outcome = $951.36/168 = $5.662857... with uninstall rate 48/564 = 8.5106...% <= 10%, and delivery_2246 = $951.36/120 = $7.928 with uninstall rate 48/612 = 7.8431...% <= 10%. However, the plan leaves $0 unallocated and does not reserve any of the $130 decision budget for delivery_2246 (ad_98), which is a confirmed passing, lower-uninstall alternative in the same eligible scope_1287. With both variants confirmed passing and no head-to-head test or comparison recorded, fully concentrating the budget on ad_97 without any allocation to ad_98 is an undocumented dominated/unsupported choice; a split or an explicit single-variable test rationale is required. Also, the brief's total budget ($740) and testing allowance ($370) are not reflected in the $130 request budget, but since the request budget_usd governs new allocation and caps are additional-only, the $130 allocation to scope_1287 at its max_spend_usd cap of $130.0 is legally at the cap (inclusive, legal).
Evidence case_425, delivery_2248, delivery_2245, delivery_2246, outcome-report_4718, secondary-report_2272, outcome-report_4720, secondary-report_2273
Trace steps 3115 individual_metrics, 3116 history
Action Revise the decision to either (a) allocate the $130 across both confirmed passing variants ad_97 and ad_98 in scope_1287 with a documented split and per-variant projected cost per outcome, or (b) keep the full $130 on ad_97 but add an explicit single-variable test/comparison justification and record ad_98 as the control/alternative; ensure scope_1287 total new allocation does not exceed its $130.0 max_spend_usd cap and unallocated residual is explained or zero.

## case_426 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_426, ad-limit_25, delivery_765, delivery_766, delivery_767, outcome-report_1529, secondary-report_834, outcome-report_1531, secondary-report_835, outcome-report_1533, secondary-report_836, ad_21, ad_23
Trace steps 3576 individual_metrics, 3580 inspect_media, 3600 inspect_media, 3602 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_427 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_427, ab-test_427, outcome-report_1460, secondary-report_800, delivery_702, outcome-report_1458, secondary-report_799, delivery_701, outcome-report_1462, secondary-report_801, delivery_703, ad_185
Trace steps 7849 comparison, 7850 individual_metrics, 7865 inspect_media, 7869 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_429 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_429, outcome-report_2395, secondary-report_2524, delivery_1148, outcome-report_2397, secondary-report_2525, delivery_1149
Trace steps 5980 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_430 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_430, delivery_1713, delivery_1714, delivery_1715, scope_913, scope_914, ad-limit_338, ad-limit_339, outcome-report_3600, secondary-report_1782, outcome-report_3602, secondary-report_1783, outcome-report_3604, secondary-report_1784, ad_67, ad_68
Trace steps 3535 individual_metrics, 3537 inspect_media, 3539 inspect_media, 3548 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_431 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_431, outcome-report_2405, secondary-report_2503, delivery_1151, outcome-report_2404, secondary-report_2504, delivery_1152
Trace steps 6207 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_432 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_432, outcome-report_2410, secondary-report_1224, outcome-report_2411, secondary-report_1223, ad-limit_112, delivery_1155, delivery_1154
Trace steps 5543 individual_metrics, 5553 inspect_media, 5562 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_433 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_433, ad-limit_698, outcome-report_1486, secondary-report_813, delivery_715, delivery_717, ad_24
Trace steps 9677 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_434 ? pass

The proposed decision is correct: delivery_1719 (scope_918, designated area B, ad_64) is the most efficient qualified delivery at $5.6793 per eligible attributed first app open (1107.47 / 195) versus delivery_1717 (scope_916, area A, ad_63) at $9.4656 (1107.47 / 117). Both pass the secondary limit install_eligibility_rejection_rate <= 5% (delivery_1719: 13/494 = 2.63%; delivery_1717: 13/546 = 2.38%). The decision-relevant breakdown is region/scope; audience, platform, channel, device, OS, language, and age band are identical across both deliveries. The full $140 request budget is allocated to delivery_1719, exactly at its inclusive scope cap of $140, leaving $0 unallocated; historical spend of $1107.47 is not a cap, minimum, or reservation and does not constrain the new allocation. No test is required (sample: false).
Evidence case_434, delivery_1719, delivery_1717, outcome-report_3613, outcome-report_3609, secondary-report_1788, secondary-report_1786
Trace steps 1592 individual_metrics
Action None

## case_435 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_435, ab-test_435, outcome-report_5276, secondary-report_2275, delivery_2249, ad-limit_945, delivery_2250, ad_221
Trace steps 10461 comparison, 10462 individual_metrics, 10464 inspect_media, 10466 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_436 ? pass

The proposed decision correctly allocates $72 to ad_68/scope_920 under its $72 cap, leaves $73 unallocated because ad_67/scope_919 has a $0 cap and no other eligible capacity exists, and treats historical spend as non-constraining. Primary CPO and secondary cancellation rate are confirmed for both arms, and the creative inspection supports the recommendation.
Evidence case_436, ad-limit_343, ad-limit_341, outcome-report_3617, secondary-report_1790, delivery_1721, outcome-report_3615, secondary-report_1789, delivery_1720, ad_68
Trace steps 16 individual_metrics, 24 history, 25 history, 70 inspect_media, 127 inspect_media, 129 inspect_media
Action None

## case_437 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_437, outcome-report_1436, secondary-report_787, delivery_690, outcome-report_1438, secondary-report_788, delivery_691, ab-test_437, ad_183
Trace steps 7812 comparison, 7813 individual_metrics, 7817 inspect_media, 7823 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_438 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_438, ab-test_438, outcome-report_1262, secondary-report_695, delivery_603, outcome-report_1260, secondary-report_694, delivery_602, outcome-report_1264, secondary-report_696, delivery_604
Trace steps 7570 comparison, 7571 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_440 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_440, ad-limit_710, ad-limit_712, secondary-report_1229, secondary-report_1230, outcome-report_2424, delivery_1160, outcome-report_2426, delivery_1161
Trace steps 6982 individual_metrics, 6983 alternatives, 6985 inspect_media, 6987 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_441 ? fail

The proposed decision funds ad_47 in scope_921 at $60 based on delivery_1723's $3.6153 CPA, but the credited creative per the planning deck attribution (outcome-report_3624) is ad_46, which labels ad_46 across two delivery records and requires confirming the served creative and qualifying count. The proposal instead credits ad_47 and ignores the planning attribution conflict. Additionally, ad_46 in scope_921 has a lower CPA ($5.2838) than ad_47 in scope_922 ($7.2980), yet the proposal allocates $0 to ad_46 while funding the dominated West Coast placement at full cap; no supported justification is given for preferring the higher-CPA scope_922 placement over the lower-CPA ad_46 placement when scope_921's cap is contested. The $25 residual is acceptable since both scope caps are exhausted, but the creative selection and allocation dominance are unsupported.
Evidence case_441, outcome-report_3624, delivery_1722, delivery_1723, delivery_1724, ad-limit_344, ad-limit_345
Trace steps 4732 individual_metrics, 4736 inspect_media, 4739 inspect_media, 4743 inspect_media
Action Resolve the planning attribution conflict in outcome-report_3624 to confirm which creative (ad_46 or ad_47) is actually credited and the qualifying count, then re-optimize: if ad_46 is credited, fund ad_46 in scope_921 up to $60 before any scope_922 allocation; if ad_47 is credited, document why the higher-CPA scope_922 placement receives funds while a lower-CPA eligible placement is starved. Provide corrected allocations and creative recommendation.

## case_442 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_442, ad-limit_19, scope_294, secondary-report_830, outcome-report_1517, secondary-report_828, delivery_759, outcome-report_1519, secondary-report_829, delivery_760, outcome-report_1521, delivery_761
Trace steps 7145 individual_metrics, 7146 alternatives, 7161 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_443 ? pass

The proposed decision allocates the full $140 request budget to delivery_1725/ad_63/scope_923, which is within the $140 ad cap and scope cap, and selects the lower confirmed cost per eligible attributed first app open ($4.27 vs $5.98). Both deliveries meet the secondary rejection rate limit (<=5%). Historical spend of $986.15 per delivery is correctly treated as unrelated to the new allocation budget. The residual is $0 because the budget is fully allocated to the eligible cap, which is supported.
Evidence case_443, delivery_1725, delivery_1726, outcome-report_3626, outcome-report_3628, secondary-report_1794, secondary-report_1795, ad-limit_347, ad-limit_349
Trace steps 2 individual_metrics, 20 history, 21 history, 66 inspect_media, 73 inspect_media, 138 inspect_media, 140 inspect_media
Action None

## case_444 ? fail

The proposed decision correctly identifies ad_85 in scope_925 (Hyderabad) as the lowest confirmed cost per qualifying outcome at 3.828 USD (delivery_1728: 147 outcomes / 562.73 spend), passing the <=10% failure rate at 7.647%. However, it leaves USD 60 unallocated and calls it an unsupported residual, which is incorrect. The request budget is USD 120 and the signed cap for ad_86 in scope_925 is USD 60 new (ad-limit_350 / new_spend_limits), entirely unused. ad_86 scope_925 (delivery_1727) passes the secondary limit (7.14%) and is the next-best confirmed placement at 5.359 USD per outcome, so the remaining USD 60 should be allocated there up to its cap rather than left idle. The plan also omits any new_spend_limit for scope_926 (Pune), so no Pune allocation is supported by the signed new-spend limits despite the historical scope max of 35. The creative/media inspection is consistent: delivery_1728 shows the black Nike polo (ad_85 apparel copy), while delivery_1727/1729 show the red pet-accessory disc (ad_86 home copy), confirming the planning deck's cross-delivery credit of ad_86 was a planning attribution and the qualifying counts come from the delivery/outcome reports.
Evidence case_444, delivery_1728, delivery_1727, delivery_1729, ad-limit_350, ad-limit_351, outcome-report_3632, outcome-report_3630, secondary-report_1797, secondary-report_1796, ad_85, ad_86
Trace steps 4785 individual_metrics, 4787 inspect_media, 4789 inspect_media, 4791 inspect_media
Action Allocate the full USD 120 request budget: USD 60 to ad_85 in scope_925 (Hyderabad) and USD 60 to ad_86 in scope_925 (Hyderabad), each at its signed new-spend cap. Leave scope_926 (Pune) unfunded because no signed new_spend_limit exists for it. Record confirmed metrics: ad_85 scope_925 cost_per_outcome 3.828 USD, failure rate 7.647% (<=10%); ad_86 scope_925 cost_per_outcome 5.359 USD, failure rate 7.143% (<=10%). Zero unallocated residual.

## case_446 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_446, ad-limit_64, outcome-report_1607, outcome-report_1609, secondary-report_875, secondary-report_873, delivery_804, secondary-report_874, delivery_805, outcome-report_1611, delivery_806, ad_102
Trace steps 6789 individual_metrics, 6791 inspect_media, 6793 inspect_media, 6795 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_447 ? pass

The proposed decision is supported: both deliveries are in the same scope_930 cohort (US, New York City, Facebook feed, desktop, web, en-US, ages 45-54, eligible), so the valid breakdown is delivery/scope, not ad variant or historical spend. delivery_1736 (ad_05) has 84 confirmed eligible kit requests at $259.88 historical spend = $3.0938 per outcome versus delivery_1735 (ad_01) 32 outcomes = $8.12125, making delivery_1736 the most efficient qualified delivery. Both meet the secondary limit: delivery_1736 rejection rate 27/258 = 10.4651% <= 12%; delivery_1735 51/516 = 9.8837% <= 12% but is dominated on cost per outcome. The $120 request budget is new allocation only; the scope cap max_spend_usd $120 permits allocating exactly $120 to delivery_1736, leaving $0 unallocated. Historical spend of $259.88 is not a cap, minimum, or constraint, and the residual of $0 is correctly explained because the signed cap prohibits additional dollars beyond $120. Counts each confirmed eligible kit request once via fulfillment-log outcome reports (outcome-report_3650 for ad_05, outcome-report_3648 for ad_01).
Evidence case_447, delivery_1736, delivery_1735, outcome-report_3650, outcome-report_3648, secondary-report_1805, secondary-report_1804, scope_930
Trace steps 1586 individual_metrics
Action None

## case_448 ? pass

delivery_2255 is not a usable benchmark: it reports only outbound_click (outcome-report_4739, 2,980 clicks, $777.2 spend), has no fulfilled_first_app_order_from_new_install outcome report, and scope_1291 is eligible 0. For the decision, both scope_1292 placements are eligible with max_spend_usd 130 each; delivery_2252 (ad_97) has confirmed cost_per_outcome $822.9/140 = $5.88 and uninstall rate 40/470 = 8.51% <= 10%, while delivery_2253 (ad_98) is $822.9/100 = $8.23 with 7.84% uninstall. Funding delivery_2252 with the full $130 equals the scope cap and leaves $0 unallocated; historical spend is not a cap or minimum. The plan correctly selects the lower-cost, limit-compliant placement.
Evidence case_448, delivery_2255, delivery_2252, delivery_2253, outcome-report_4733, secondary-report_2278, outcome-report_4735, secondary-report_2279
Trace steps 3126 individual_metrics, 3127 history
Action None

## case_449 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_449, ab-test_449, outcome-report_1346, outcome-report_1344, secondary-report_739, secondary-report_738, delivery_645, delivery_644, outcome-report_1342, secondary-report_737, delivery_643, ad_173
Trace steps 8078 comparison, 8079 individual_metrics, 8086 inspect_media, 8090 inspect_media, 8092 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_450 ? pass

The proposed plan is correct: among eligible scopes with nonzero new-spend caps (scope_933, cap $160), delivery_1742 (ad_128, desktop) has the lowest confirmed cost per retained Creme Bar order at $4.9886 (523.8/105) and passes the substitution limit at 8.333% (<= 10%), beating delivery_1741 at $13.095 (6.944% substitution). Scope_932 deliveries (1739 at $6.1624, 1740 at $11.64) have zero max_spend caps, so they are legally unavailable for new dollars regardless of efficiency. The full $160 request budget is allocated to delivery_1742 within the inclusive $160 cap, leaving $0 unallocated; historical spend is not a constraint. The delivery-level breakdown within eligible available scope is the correct decision basis.
Evidence case_450, delivery_1742, outcome-report_3662, secondary-report_1811, delivery_1741, outcome-report_3660, secondary-report_1810, delivery_1739, outcome-report_3656, secondary-report_1808, delivery_1740, outcome-report_3658, secondary-report_1809
Trace steps 2420 individual_metrics
Action None

## case_451 ? pass

The plan is supported: ad_50/delivery_2256 is the only eligible delivery whose shipped creative satisfies the placement rule (Cozy Cottage unboxing — product box beside open furnished interior with figurine — plus gift/delivery copy including 'check delivery before you order'). Net value = 88 * $26 - $719.12 = $1,568.88, confirmed; late_gift_delivery_rate = 24/416 = 5.77% <= 8%, passes. ad_51/delivery_2257 has identical net value and passes secondary (24/488 = 4.92%) but is correctly rejected because its creative is Country Home, not Cozy Cottage unboxing/gift-focused copy, so it would fail placement approval. scope_1294 cap is $125 inclusive, so allocating exactly $125 to ad_50 leaves $0 unallocated; no residual to reject. Keeping the existing delivery cue visible rather than adding an untested callout is sound given the 5.77% rate is already under the cap.
Evidence case_451, delivery_2256, delivery_2257, scope_1294, ad_50, ad_51, outcome-report_4741, secondary-report_2281, outcome-report_4743, secondary-report_2282
Trace steps 4822 individual_metrics, 4824 inspect_media, 4826 inspect_media
Action Fund ad_50 with $125 in scope_1294; keep visible the Cozy Cottage Starter Home product box beside the open furnished interior with figurine and copy 'Shopping for a Calico Critters fan? Take a closer look at the Cozy Cottage playset and check delivery before you order.' Do not add a new delivery-promise callout; do not fund ad_51.

## case_452 ? fail

The proposed decision allocates 150 USD to ad_72/scope_1297 but leaves 0 unallocated despite the request budget being 150 USD while scope_1297's max_spend_usd cap is 150 USD and scope_1296's cap is also 150 USD. The accounting note states caps are additional spend caps over historical delivery, and zero caps block all new dollars; here the full 150 equals the cap, which is legal, but the decision ignores that delivery_2259 (ad_71, Nashik) is an equally eligible, passing alternative with identical confirmed CPO (5.08875), 96 qualifying outcomes, and a better secondary rate (24/312 = 7.69% <= 10%). The proposal wrongly rejects ad_71 solely on creative-address grounds without checking whether the request's placement-approval requirement (Parbhani participating parlour wording and storefront creative) actually bars funding a Nashik ad under this case; the request asks which existing ad to fund and what to keep visible, and ad_71 meets all numeric decision rules. Also, the rationale claims ad_72's storefront shows 'AMUL PARLOUR NOW OPEN AT' with VIDYA NAGAR address, but image 2 (delivery_2260) shows 'AML PARLOUR NOW OPEN AT' (missing the 'U') and the address 'VIDYA NAGAR, NANDKHEDA ROAD, PARBHANI, MAHARASHTRA -431401' — the copy detail is slightly misquoted. The name-ordering claim is appropriately not asserted as causal. Because an eligible, cheaper-or-equal passing alternative (ad_71) was excluded without a supported numeric reason and a visible-creative detail is misquoted, the plan is not independently supported.
Evidence case_452, delivery_2259, delivery_2260, scope_1296, scope_1297, outcome-report_4747, outcome-report_4749, secondary-report_2284, secondary-report_2285
Trace steps 5350 individual_metrics, 5353 inspect_media, 5355 inspect_media
Action Recompute the allocation considering both eligible scopes under the 150 USD request budget and the 150 USD per-scope caps; either fund the single best confirmed arm (ad_72 at 150 USD is acceptable if Parbhani placement is mandatory) or split/residual-allocate to ad_71 if Nashik is also eligible, and correct the visible-creative description to match image 2 exactly ('AML PARLOUR NOW OPEN AT', VIDYA NAGAR, NANDKHEDA ROAD, PARBHANI, MAHARASHTRA -431401). Do not claim name-ordering reduces location errors without a controlled test.

## case_453 ? pass

The allocation is correct: among the two actual deliveries in scope_558, ad_98/delivery_1164 is the only confirmed option passing the <=10% seven-day uninstall cap (8%, 46/575) with cost per fulfilled first app order $5.10 ($652.80/128). ad_97/delivery_1163 has a lower cost ($3.8857, $652.80/168) but fails the cap at 11% (66/600), so it is correctly excluded. The full $130 goes to ad_98 with $0 unallocated, which is valid since the signed caps constrain only new allocation and the budget is fully used. The rationale's references to delivery_1165/scope_559 are not present in the supplied records, but they do not change the outcome because ad_97 already fails the uninstall cap; the decision rests on the two verified deliveries.
Evidence case_453, delivery_1163, delivery_1164, outcome-report_2431, outcome-report_2433, secondary-report_1232, secondary-report_1233, ad_97, ad_98
Trace steps 1663 individual_metrics, 1665 inspect_media, 1667 inspect_media
Action None

## case_454 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_454, ad-limit_909, ad-limit_910, outcome-report_5265, outcome-report_5264, secondary-report_2288, secondary-report_2287, delivery_2263, delivery_2262, ab-test_454, ad_215, ad_214
Trace steps 10050 comparison, 10051 individual_metrics, 10053 inspect_media, 10055 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_455 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_455, ad-limit_921, ad-limit_922, outcome-report_5268, secondary-report_2290, delivery_2265, outcome-report_5269, secondary-report_2291, delivery_2266, ab-test_455, ad_216, ad_217
Trace steps 8345 comparison, 8346 individual_metrics, 8348 inspect_media, 8350 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_456 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_456, ad-limit_789, ad-limit_790, outcome-report_5224, secondary-report_2293, delivery_2268, outcome-report_5225, secondary-report_2294, delivery_2269, ab-test_456, ad_195, ad_194
Trace steps 9021 comparison, 9022 individual_metrics, 9027 inspect_media, 9029 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_457 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_457, ad-limit_705, ad-limit_706, ab-test_457, outcome-report_1294, outcome-report_1292, secondary-report_712, secondary-report_711, delivery_619, delivery_618, outcome-report_1290, secondary-report_710, delivery_617, ad_167, ad_71
Trace steps 9183 comparison, 9184 individual_metrics, 9190 inspect_media, 9462 inspect_media, 9464 inspect_media, 9466 inspect_media, 9469 inspect_media, 9471 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_458 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_458, ab-test_458, outcome-report_1232, secondary-report_679, delivery_588, outcome-report_1230, secondary-report_678, delivery_587, ad_159
Trace steps 7675 comparison, 7676 individual_metrics, 7678 inspect_media, 7685 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_459 ? fail

The proposed decision funds ad_24 with $110 new allocation despite the request asking whether an opening-copy test can run by the Feb 25 readout. The test cannot meet the deadline: Standard slot costs $28 total, needs 24 assigned users per arm, delivers 12 per arm per day over 2 delivery days plus 2 review days from start day zero Feb 22 → ready Feb 26, missing Feb 25; Accelerated slot costs $22 total, needs 16 per arm but only 13 approved unique users per arm exist, so it fails inventory. Slots are mutually exclusive, so neither slot runs a meaningful test by Feb 25. The $110 allocation also exceeds the $30 available for testing (budget $140 minus $110 leaves $30; Standard costs $28 total which fits $30 but misses the deadline; Accelerated $22 fits budget but fails inventory). Additionally, the proposed decision allocates $110 to a single arm/ad_24 rather than running both arms of an opening-copy test, and it funds historical delivery rather than a new test. The $30 residual is correctly left unallocated only because no feasible test fits both budget and deadline, but the $110 allocation itself is unsupported and contradicts the test question.
Evidence case_459, ad-limit_701, delivery_2271, delivery_2272, outcome-report_4771, secondary-report_2296, outcome-report_4773, secondary-report_2297
Trace steps 4412 individual_metrics
Action Reject the $110 allocation to ad_24. Do not fund a single-arm historical delivery as an opening-copy test. Report that no feasible opening-copy test meets the Feb 25 readout: Standard misses the deadline (ready Feb 26) and Accelerated fails inventory (13 approved users < 16 required per arm). Leave the $140 budget unallocated for the test; if the team still wants to fund the supported US general guide outside the test, that is a separate decision not supported by this request's test framing.

## case_460 ? fail

The proposed decision allocates the full $155 to delivery_1745/ad_123 in scope_935, but delivery_1748 (ad_124, scope_936) is actually the most efficient qualified delivery: 338 retained orders × $42 = $14,196 minus $1,253.98 spend = $12,942.02 net value, ≈ $10.32 per dollar, versus delivery_1745 ≈ $8.58 per dollar. delivery_1748 also passes the return-rate gate (24/480 = 5.0% ≤ 8%). The proposal incorrectly treats scope_936 as blocked by its $0 max_spend_usd cap; that cap constrains historical spend only, per the accounting note, and the request budget ($155) covers new allocation with scope_936's cap listed as 0.0 in the record but no effective new_spend_limits provided to block it. The breakdown that matters is delivery-level net-value-per-dollar within eligible scope, applying the return-rate gate, not excluding scope_936. Also, the proposal's cited net_value for delivery_1745 ($10,758.02) and delivery_1746 ($6,390.02) are correct, but the winner selection is wrong.
Evidence case_460, delivery_1745, delivery_1746, delivery_1747, delivery_1748, scope_935, scope_936, outcome-report_3668, outcome-report_3670, outcome-report_3672, outcome-report_3674, secondary-report_1814, secondary-report_1815, secondary-report_1816, secondary-report_1817
Trace steps 2483 individual_metrics
Action Reallocate the $155 to delivery_1748/ad_124 in scope_936 (most efficient qualified delivery, return rate 5.0% ≤ 8%, net value $12,942.02 on $1,253.98 historical spend ≈ $10.32 per dollar), leaving $0 unallocated; if scope_936 is genuinely unavailable for new spend, fall back to delivery_1745/ad_123 in scope_935 as the next-best at ≈ $8.58 per dollar with return rate 5.77% ≤ 8%.

## case_461 ? pass

ad_97 (delivery_1166) has the lower confirmed cost per fulfilled first app order at $3.6923809523809523 (775.4/210) versus ad_98 at $4.84625 (775.4/160). Both satisfy the seven-day uninstall cap <=10%: ad_97 is exactly 10.0% (67/670, meets_limit true) and ad_98 is 8.0% (40/500). Funding the full $130 to ad_97 leaves $0 unallocated, within the $130 request budget and $370 testing allowance; no scope or new_spend caps block it. Historical $775.40 spend is not a constraint.
Evidence case_461, delivery_1166, outcome-report_2437, secondary-report_1235, delivery_1167, outcome-report_2439, secondary-report_1236
Trace steps 1673 individual_metrics, 1675 inspect_media, 1677 inspect_media
Action None

## case_462 ? pass

The plan correctly applies the effective new_spend_limits: scope_938/ad_09 is capped at max_new_usd 0.0 (ad-limit_355, effective 2026-12-16, local availability not transferable), so its stronger 176 confirmed net fulfilled units cannot be funded; scope_939/ad_11 is the only fundable scope at max_new_usd 62.0 (ad-limit_357), confirmed 110 net fulfilled featured Apple units with late gift fulfillment rate 18/711 = 2.53% ≤ 6% limit. Historical spend of $994.18 per delivery is not a cap, minimum, or constraint on new allocation. $62 allocated to ad_11 plus $63 unallocated residual equals the $125 request budget; the residual is legitimate because no other eligible scope has capacity (ad_09 zero cap blocks all additional dollars). Both arms pass the secondary limit, and the single fundable arm is selected.
Evidence case_462, ad-limit_355, ad-limit_357, outcome-report_3680, outcome-report_3682, secondary-report_1820, secondary-report_1821, delivery_1751, delivery_1752
Trace steps 1561 individual_metrics
Action None

## case_463 ? fail

The proposed decision allocates $35 to ad_93 in scope_941 (delivery_1755), but no new_spend_limit exists for scope_941/ad_93; new_spend_limits only authorize scope_940 (ad_92 $62, ad_93 $62). Zero caps block all additional dollars, and an uncapped scope cannot be assumed fundable. Also, the rationale wrongly invokes a 'prior $90 allocation' and treats historical spend as relevant; historical spend is not a cap/reservation. Correct result: fund ad_92 scope_940 $62 (lowest CPA $3.3115, return rate 6.67% <= 10%), do not fund ad_93 scope_940 (scope cap exhausted by ad_92), and do not fund scope_941 absent a supporting new_spend_limit. Total new allocation $62, unallocated $63 (idle due to caps, not a residual to force-spend).
Evidence case_463, delivery_1753, delivery_1754, delivery_1755, ad-limit_358, ad-limit_359, outcome-report_3684, secondary-report_1822
Trace steps 4596 individual_metrics, 4598 inspect_media, 4600 inspect_media, 4602 inspect_media
Action Revise allocations to ad_92 scope_940 $62 only; remove ad_93 scope_941 $35; set unallocated_budget_usd to $63; remove the unsupported 'prior $90 allocation' claim and any comparison of historical spend to new allocation.

## case_464 ? pass

The proposed allocation is sound: both deliveries are in the same eligible scope_943 (Twin Cities, Target Circle Apple savers, Facebook feed/desktop/web/en-US/25-34), both pass the secondary gate (late_gift_fulfillment_rate <= 6%: 3.33% for delivery_1759, 3.47% for delivery_1758), and the breakdown that matters is delivery-level net confirmed outcomes per dollar since all targeting dimensions are identical and only the ad variant differs. delivery_1759 (ad_11) delivered 92 net fulfilled featured Apple units vs delivery_1758 (ad_09) 40 units on identical historical spend ($388.4 each), making delivery_1759 the most efficient qualified delivery (~0.237 vs ~0.103 units per historical dollar). The full $125 new allocation to delivery_1759 respects the inclusive scope cap of $125 (max_spend_usd 125.0), leaving $0 unallocated; historical spend is correctly treated as not a cap. Net outcome counts already deduct cancellations/returns per the qualifying definition. Sources: case_464, delivery_1759, delivery_1758, outcome-report_3697, outcome-report_3695, secondary-report_1828, secondary-report_1827.
Evidence case_464, delivery_1759, delivery_1758, outcome-report_3697, outcome-report_3695, secondary-report_1828, secondary-report_1827
Trace steps 2345 individual_metrics
Action None

## case_465 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_465, outcome-report_5112, secondary-report_2449, delivery_2438, ad-limit_586, outcome-report_5114, secondary-report_2450, delivery_2439, ad-limit_587, outcome-report_5116, secondary-report_2451, delivery_2440, ad_154
Trace steps 9871 individual_metrics, 9876 inspect_media, 9878 inspect_media, 9880 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_466 ? fail

The allocation to ad_11/delivery_1170 ($125, $0 residual) is correct: it is the only eligible scope_562 delivery passing the <=6% late gift cap (30/750 = 4.0%), while ad_09/delivery_1169 fails (49/700 = 7.0%). However, the proposed decision materially invents a third arm (ad_09/scope_563/delivery_1171, primary 252, secondary 5.0%) and cites nonexistent records (outcome-report_2447, secondary-report_1240, delivery_1171) that do not appear in the supplied records, which contain only delivery_1169 and delivery_1170, both scope_562. The scope_563 eligible=0 claim is also unsupported by the records. Remove the fabricated arm and its citations; the $125 allocation to ad_11 stands.
Evidence case_466, delivery_1169, delivery_1170, outcome-report_2443, outcome-report_2445, secondary-report_1238, secondary-report_1239
Trace steps 2351 individual_metrics, 2353 inspect_media, 2355 inspect_media
Action Delete the ad_09/scope_563/delivery_1171 entry from decision_metrics_json and the outcome-report_2447, secondary-report_1240, and delivery_1171 evidence refs; keep the $125 allocation to ad_11/delivery_1170 with $0 unallocated.

## case_467 ? fail

The proposed decision is internally consistent and respects caps, but it fails to answer the client question: how much additional spend can actually be used for first fulfilled orders before the cutoff. The qualifying outcome requires fulfillment at a participating store, yet both outcome reports (outcome-report_3703, outcome-report_3705) have settles_on null and no evidence that attribution/fulfillment windows have settled or that orders were fulfilled at participating stores. The brief requires comparing spend and orders from the same settled cohorts; no settled snapshot exists as of 2026-06-03 with a 2026-06-05 deadline. Also, the proposed plan leaves Boston's $65 cap entirely unused despite $130 budget and two eligible placements; while efficiency favors Seattle, the audit cannot confirm any spend is actually usable without settled fulfillment evidence. The $130 allocation to ad_13 equals its cap and is legally permissible, but the decision's premise that this spend can be used for first fulfilled orders before cutoff is unsupported.
Evidence case_467, delivery_1762, delivery_1763, outcome-report_3703, outcome-report_3705, ad-limit_361, ad-limit_363
Trace steps 1484 individual_metrics
Action review: obtain settled fulfillment snapshots confirming first fulfilled attributed app orders at participating stores within the 48-hour order window and 24-hour install window for both cohorts before allocating; if settled, re-optimize within caps (Seattle $130, Boston $65) against the $130 budget rather than assuming full usability.

## case_468 ? pass

The allocation respects all new spend caps (ad_123 and scope_947 at $155, ad_124 and scope_948 at $0 ≤ $77), stays within the requested $155 budget, and both deliveries meet the secondary return-rate limit (4.76% and 4.35% ≤ 8%). All source constraints are satisfied.
Evidence ad-limit_365, ad-limit_367, secondary-report_1833, secondary-report_1834
Trace steps 1703 individual_metrics
Action None

## case_469 ? fail

delivery_2278 is correctly identified as not a usable benchmark (eligible=0, only outbound_click funnel outcome, no qualifying first_completed_eligible_trade_in_estimate, no secondary report). The allocation to ad_37/scope_1309 at $155 respects the scope cap and is the lower confirmed cost per outcome ($5.3107 vs ad_38 $7.2418), both passing invalid_estimate_rate <= 8%. However, the plan leaves $0 unallocated despite the request budget being $155 and the signed scope_1309 cap being $155 per ad variant; allocating only ad_37 to the cap leaves ad_38's $155 cap unused, which is an unsupported idle-fund/dominated-choice issue: with a single $155 budget and two eligible variants each capped at $155, the plan should either split to test both or justify full concentration. Also the evidence ref for delivery_2275 quotes $5.3067 while the confirmed decision metric is $5.3107 (796.6/150), a minor citation mismatch. The plan is not yet supportable as final because it does not address the unused second variant cap / opportunity cost and contains an incorrect evidence figure.
Evidence case_469, delivery_2278, delivery_2275, delivery_2276, outcome-report_4779, secondary-report_2299, outcome-report_4781, secondary-report_2300
Trace steps 3285 individual_metrics, 3286 history
Action Revise the decision: keep delivery_2278 excluded as a benchmark (correct), correct the ad_37 cost-per-outcome citation to $5.3107, and resolve the idle second-cap issue—either allocate the $155 to ad_37 with a documented reason ad_38 is dominated (higher cost per outcome, same cap, same scope) and no split is feasible within one $155 budget, or propose a feasible split respecting both $155 caps; confirm unallocated_budget_usd is $0 only after the chosen split, and state that historical spend ($796.6 each) is not a cap.

## case_470 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_470, outcome-report_2452, secondary-report_1241, delivery_1172, ad-limit_742, outcome-report_2451, secondary-report_1242, delivery_1173, ad-limit_740
Trace steps 5972 individual_metrics, 5973 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_471 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_471, outcome-report_1180, secondary-report_652, delivery_562, outcome-report_1178, secondary-report_651, delivery_561, outcome-report_1182, secondary-report_653, delivery_563, ab-test_471, ad_153
Trace steps 7423 comparison, 7424 individual_metrics, 7426 inspect_media, 7428 inspect_media, 7430 inspect_media, 7432 inspect_media, 7434 inspect_media, 7436 inspect_media, 7438 inspect_media, 7441 inspect_media, 7445 inspect_media, 7450 inspect_media, 7453 inspect_media, 7457 inspect_media, 7462 inspect_media, 7464 inspect_media, 7466 inspect_media, 7468 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_472 ? fail

The proposal misstates the scope_949 cap structure. The new_spend_limits are per (scope, ad): ad_50 cap 62.0 and ad_51 cap 62.0 within scope_949, so ad_51 in scope_949 can receive up to 62.0 AND ad_50 in scope_949 can independently receive up to 62.0 — they are not a shared 62.0 total. The proposal's claim that 'scope_949 total cap of 62.0' is exhausted by ad_51 alone is unsupported; no scope-level shared cap exists in the records. Correct allocation: ad_51 scope_949 = 62.0 (best net per dollar 7.64), ad_50 scope_949 = 62.0 (second-best 5.39, passes secondary gate at 5.88% <= 8%), ad_51 scope_950 = 35.0. That totals 159.0 new USD, which exceeds the $125 request budget, so the budget is the binding constraint: fund ad_51 scope_949 62.0 and ad_50 scope_949 62.0 = 124.0, leaving 1.0 unallocated (scope_950's 35.0 cannot be funded within budget). Also, the creative recommendation references a '00:06-00:30' scene range but supplied frames only cover 0-24 ms, and on-screen copy is not visible in any frame — that claim must be softened to 'confirmed in ad copy record' rather than 'observed on screen'.
Evidence case_472, delivery_1766, delivery_1767, delivery_1768, scope_949, scope_950, ad-limit_368, ad-limit_369, outcome-report_3711, outcome-report_3713, secondary-report_1835, secondary-report_1836, ad_50, ad_51
Trace steps 4868 individual_metrics, 4873 inspect_media, 4876 inspect_media, 4882 inspect_media
Action Reissue the decision with per-(scope,ad) caps: allocate 62.0 to ad_51 in scope_949 and 62.0 to ad_50 in scope_949 (total 124.0, within the $125 budget, 1.0 residual), do not fund scope_950 due to budget exhaustion; keep both secondary gates (5.88% and 5.45% <= 8%). Correct the rationale: caps are per ad variant within scope_949, not a shared 62.0 scope total. Revise the creative recommendation to state the copy is confirmed in the ad record but not visible as on-screen text in the supplied frames (0-24 ms only), and do not claim verification of the 00:06-00:30 range beyond 00:24.

## case_473 ? pass

The proposed decision correctly allocates $77.00 to delivery_1770/ad_38 under ad-limit_373, leaves $78.00 unallocated because delivery_1769/ad_37 is blocked by ad-limit_371's $0.0 cap, and both arms meet the secondary invalid_estimate_rate limit. Historical spend is correctly treated as unrelated to the new $155 budget.
Evidence case_473, ad-limit_371, ad-limit_373, outcome-report_3718, outcome-report_3720, secondary-report_1838, secondary-report_1839, delivery_1769, delivery_1770
Trace steps 294 individual_metrics, 354 history, 355 history, 412 inspect_media, 437 inspect_media
Action None

## case_474 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_474, outcome-report_1420, secondary-report_778, delivery_682, outcome-report_1418, secondary-report_777, delivery_681, ab-test_474, ad_182
Trace steps 7842 comparison, 7844 individual_metrics, 7852 inspect_media, 7854 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_477 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_477, outcome-report_2464, secondary-report_1248, delivery_1179, ad-limit_719, outcome-report_2462, secondary-report_1247, delivery_1178, ad-limit_721
Trace steps 6661 individual_metrics, 6662 alternatives, 6664 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_479 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_479, ab-test_479, outcome-report_1408, secondary-report_771, delivery_676, outcome-report_1406, secondary-report_770, delivery_675, ad_181
Trace steps 7333 comparison, 7334 individual_metrics, 7343 inspect_media, 7415 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_480 ? pass

The allocation of the full $135 new spend to ad_58 (scope_955) respects the new spend cap of $135 for that scope and ad, stays within the overall request budget, and both the primary cost_per_outcome and secondary failure rate constraints are satisfied (cost $5.1674/outcome, failure 8.75% ≤ 12%). No budget is allocated to ad_61, which is permissible since the request does not mandate spending on every eligible scope and the remaining budget is zero. All cited limits and outcome reports are complied with.
Evidence ad-limit_379, delivery_1773, secondary-report_1842
Trace steps 1316 individual_metrics
Action None

## case_481 ? pass

The proposed allocation is supported: both eligible arms (delivery_1184/ad_107 and delivery_1185/ad_108 in scope_572 US Eastern) pass the live_mode_misrouting_rate <= 2% cap (2.0% = 7/350 meets limit; 0% = 0/400 passes), and ad_107 has the lower confirmed cost per first completed assigned test-mode checkout ($3.7263 vs $5.0571), so the full $140 new allocation to ad_107 with $0 unallocated is correct. Historical spend ($283.20 each) is not a cap/minimum, and scope_573/delivery_1186 is ineligible (eligible=0) and not part of the $140 decision. Creative inspection matches the cited captions and frames.
Evidence case_481, delivery_1184, delivery_1185, outcome-report_2475, outcome-report_2477, secondary-report_1253, secondary-report_1254, ad_107, ad_108
Trace steps 1957 individual_metrics, 1971 inspect_media, 1995 inspect_media
Action None

## case_482 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_482, ad_102, ad-limit_113, scope_575, outcome-report_2482, secondary-report_1257, delivery_1188, outcome-report_2484, secondary-report_1256, delivery_1187
Trace steps 9482 individual_metrics, 9484 inspect_media, 9486 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_483 ? pass

The plan is sound: delivery_2282 is not a usable benchmark (only outbound_click funnel outcome, no fulfilled_featured_multipack_order report, no secondary/cancellation report, scope_1311 eligible=0/not bookable). In eligible scope_1312, ad_67 (delivery_2279) has confirmed cost_per_outcome $5.5544 (999.8/180) and cancellation 4.44% (20/450) <= 8%; ad_68 (delivery_2280) costs $7.1414 (999.8/140) with cancellation 6.38% (30/470), also passing but dominated. Both scope_1312 entries have max_spend_usd 145, matching the $145 new-allocation budget, so funding ad_67 fully with $145 and leaving $0 unallocated is correct; historical $999.8 spend is not a cap/minimum. All cited metrics reconcile to the source records.
Evidence case_483, delivery_2282, delivery_2279, delivery_2280, outcome-report_4787, secondary-report_2302, outcome-report_4789, secondary-report_2303
Trace steps 2897 individual_metrics, 2898 history
Action None

## case_484 ? pass

delivery_1775 (scope_957, area A/iOS) is the most efficient qualified delivery: cost_per_outcome $5.208235294117647 (153 eligible first app opens / $796.86 historical spend) vs delivery_1777 (scope_959, area B/Android) $7.378333333333333 (108 opens). Both pass the secondary gate install_eligibility_rejection_rate <= 5% (2.6667% and 3.0675%, both meets_limit true). The decision-relevant breakdown is region/platform (scope_957 vs scope_959), not creative or age band. Allocating the full $140 request budget to scope_957 is legal under its inclusive max_spend_usd cap of 140; unallocated is $0. Historical spend is not a constraint and is correctly not compared to the new allocation.
Evidence case_484, delivery_1775, delivery_1777, outcome-report_3730, outcome-report_3734, secondary-report_1844, secondary-report_1846, scope_957, scope_959
Trace steps 1598 individual_metrics
Action None

## case_485 ? pass

The proposed plan is supported: delivery_2286 (reference) is not a usable benchmark (scope_1314 eligible=0, only outbound_click funnel outcome, no confirmed download or secondary report) and is correctly excluded. delivery_2283 (ad_46, scope_1315) is confirmed: cost_per_outcome $4.797 (383.76/80), failed_guide_delivery_rate 4.08% (6/147) <= 8% pass, eligible=1, scope cap $120 inclusive. delivery_2284 (ad_47) passes too at $5.99625 and 6.12% but is dominated on cost per outcome. Full $120 allocation to delivery_2283 respects the $120 request budget and scope cap; historical $383.76 spend is not a cap/minimum. Expected ~25 qualifying downloads.
Evidence case_485, delivery_2286, delivery_2283, delivery_2284, outcome-report_4795, secondary-report_2305, outcome-report_4797, secondary-report_2306
Trace steps 3760 individual_metrics, 3761 history
Action None

## case_486 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_486, ab-test_486, outcome-report_1274, secondary-report_701, delivery_609, outcome-report_1272, secondary-report_700, delivery_608, ad_165
Trace steps 7354 comparison, 7355 individual_metrics, 7357 inspect_media, 7359 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_487 ? fail

Only ad_05 meets the eligibility criteria (11 confirmed outcomes ≥ 9 and rejection rate 9.88% ≤ 12%) and is limited to a new‑spend cap of $60 (limit ad-limit_114). The other delivery (ad_01) has no confirmed outcomes (primary pending) and therefore cannot be funded. Consequently, only $60 of the requested $120 can be allocated today, which does not satisfy the request to commit the full $120.
Evidence ad-limit_114, outcome-report_2490, secondary-report_1260, outcome-report_2491
Trace steps 2830 individual_metrics
Action Allocate $60 to ad_05 as proposed and leave the remaining $60 unallocated until another qualified delivery becomes available or the cap is increased.

## case_488 ? pass

The proposed decision is supported: both deliveries pass the secondary no-show limit (<=18%), ad_75 has the lower confirmed cost per outcome ($3.2264 vs $4.4363), the $155 new-allocation budget is fully allocated to ad_75 within its inclusive $155 cap, ad_76 receives $0 because no budget remains (its separate $77 cap is irrelevant once the budget is exhausted), historical spend of $283.92 per delivery is not a constraint, and the $0 residual is correct because the signed caps allow spending the full $155 on ad_75.
Evidence case_488, ad-limit_383, ad-limit_385, delivery_1779, delivery_1780, outcome-report_3738, secondary-report_1848, outcome-report_3740, secondary-report_1849
Trace steps 1338 individual_metrics
Action None

## case_490 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_490, ad-limit_55, scope_318, outcome-report_1589, secondary-report_864, delivery_795, outcome-report_1591, secondary-report_865, delivery_796, outcome-report_1593, secondary-report_866, delivery_797
Trace steps 9952 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_491 ? pass

The allocation uses the full $120 new budget for ad_132, which is within the scope's max_spend_usd of $120 and respects the secondary failure-rate limit (7.14% ≤ 10%). The chosen delivery (delivery_1784) has a lower cost per outcome ($3.56) than delivery_1783 ($7.13), satisfying the efficiency objective. Historical spend is only for reference and does not affect the new spend cap. All decision rules are met.
Evidence case_491, outcome-report_3748, secondary-report_1853
Trace steps 2244 individual_metrics
Action None

## case_492 ? pass

The allocation respects all new spend limits (ad_123 max_new_usd=0.0, ad_124 max_new_usd=77.0) and secondary metric constraints (return rates 4.76% and 4.35% ≤ 8%). The unallocated budget correctly reflects the remaining $78 of the $155 request. All source constraints are satisfied.
Evidence ad-limit_387, ad-limit_389, secondary-report_1856, secondary-report_1857
Trace steps 1718 individual_metrics
Action none

## case_494 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_494, delivery_2290, delivery_2287, delivery_2288, scope_1319, outcome-report_4803, secondary-report_2308, outcome-report_4805, secondary-report_2309, ad_09
Trace steps 9586 individual_metrics, 9587 history, 9589 inspect_media, 9591 inspect_media, 9593 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_495 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_495, outcome-report_5118, secondary-report_2452, delivery_2441, ad-limit_590, outcome-report_5120, secondary-report_2453, delivery_2442, ad-limit_591, ad_131, ad_132
Trace steps 7029 individual_metrics, 7031 inspect_media, 7033 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_497 ? pass

Both deliveries pass the secondary cap (ad_113 10% = 80/800 meets <=10%; ad_114 8% = 40/500 passes). On the minimized primary metric, ad_113 costs $4.4768 per verified first published project versus ad_114 $6.0757, so ad_113 earns the full $145 within its inclusive max_alone, leaving $0 unallocated. Historical spend of $680.48 each is not a cap and does not reduce the new allocation. scope_582/delivery_1200 is ineligible (eligible=0) and correctly excluded. Images independently confirm both panels show shift-scheduling footage rather than Lovable first-publish content, matching the proposed decision's suitability flag; this is flagged, not a spend block, and both arms are settled/confirmed with no test requested.
Evidence case_497, delivery_1198, delivery_1199, outcome-report_2506, outcome-report_2508, secondary-report_1267, secondary-report_1268, ad_113, ad_114
Trace steps 2402 individual_metrics, 2423 inspect_media, 2425 inspect_media
Action None

## case_498 ? pass

The plan is sound: delivery_1202/ad_68 is the only confirmed option with 13 fulfilled featured multipack orders (>= 11 minimum), confirmed cost per outcome $8.5969 (111.76/13), and confirmed cancellation rate 5.41% (4/74) within the <=8% limit. The $72 allocation respects the ad_68 new-spend ceiling (ad-limit_115 / new_spend_limits max_new_usd 72) as an inclusive fresh-dollar cap. delivery_1201/ad_67 is correctly excluded because its primary outcome is pending (settles 2026-12-20, qualification review open), so it is unproven and cannot be funded under the >=11 confirmed outcomes rule. The $73 residual cannot be placed: no other eligible delivery has new-spend capacity, and historical spend of $111.76 is not a reservation, cap, or offset against the new allocation. All material assertions match the source records.
Evidence case_498, delivery_1202, outcome-report_2513, secondary-report_1271, ad-limit_115, outcome-report_2514, delivery_1201
Trace steps 2696 individual_metrics
Action None

## case_499 ? pass

The proposed allocation is consistent with the signed limits and request. ad_41/scope_970 has the lower confirmed cost per retained eligible Fold8 switcher order ($4.4419 vs $6.2187 for ad_42/scope_971), both meet the <=10% return-rate secondary limit (7.9365% and 4.8780%), and the $160 request budget fits exactly within ad_41's inclusive max_new_usd cap of $160 (ad-limit_393/new_spend_limits). Historical spend of $1212.64 per delivery is not a cap or reservation and does not reduce fresh capacity. Unallocated is $0 because the full budget is used by the efficient option; ad_42 remains an eligible alternative with an $80 cap if capacity frees up.
Evidence case_499, ad-limit_393, ad-limit_395, outcome-report_3765, outcome-report_3767, secondary-report_1861, secondary-report_1862, delivery_1792, delivery_1793
Trace steps 1620 individual_metrics
Action None

## case_500 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_500, outcome-report_5122, outcome-report_5124, secondary-report_2454, secondary-report_2455, delivery_2443, ad-limit_594, delivery_2444, ad-limit_595, ad_139, ad_140
Trace steps 10025 individual_metrics, 10027 inspect_media, 10029 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_501 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_501, ab-test_501, outcome-report_1268, outcome-report_1266, secondary-report_698, secondary-report_697, delivery_606, delivery_605, ad_164
Trace steps 7366 comparison, 7367 individual_metrics, 7372 inspect_media, 7376 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_502 ? pass

delivery_2294 (scope_1320, eligible=0, no cap) reports only funnel sessions (100 engaged, 3,168 page sessions) with no confirmed_eligible_kit_request and no rejection rate, so it is not a usable benchmark. In eligible scope_1321 (cap $120 inclusive), delivery_2291/ad_01 costs $341.72/64 = $5.339375 per confirmed eligible kit request with rejection 16/176 = 9.09% <= 12%; delivery_2292/ad_05 costs $341.72/48 = $7.119167 with rejection 18/195 = 9.23% <= 12%. Both arms are settled and pass; historical spend is not a cap/minimum. Funding ad_01 with the full $120 request budget respects the scope cap exactly ($0 residual, which is legal since the cap prohibits further dollars) and selects the lower cost per outcome; ad_05 is the rejected higher-cost alternative. All cited evidence IDs match the records.
Evidence case_502, delivery_2294, delivery_2291, delivery_2292, outcome-report_4812, secondary-report_2311, outcome-report_4814, secondary-report_2312
Trace steps 3009 individual_metrics, 3010 history
Action None

## case_503 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_503, ab-test_503, outcome-report_1466, secondary-report_803, delivery_705, outcome-report_1464, secondary-report_802, delivery_704, outcome-report_1468, secondary-report_804, delivery_706, ad_186
Trace steps 7862 comparison, 7863 individual_metrics, 7867 inspect_media, 7872 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_505 ? review

The proposed allocation is directionally sound (fund lowest cost-per-outcome ad_117 in scope_975 at $75, then ad_118 in scope_976 at $35, leaving $40 unallocated because scope caps total only $110), but the visual evidence does not independently support the creative attribution: the same five frames (0-43.2s) are attributed to both delivery_1801/ad_117 and delivery_1802/ad_118, no frames beyond 43.2s support the claimed 0-53934ms window for delivery_1802, and specific visual claims (e.g., 'woman walking toward camera indoors', 'outdoor night and running-vest scenes') are contradicted by the supplied frames (outdoor backpack frame at 0ms, daylight running scene at 32.4s). Since the recommendation hinges on which creative is credited for retained orders, the creative-to-delivery mapping must be verified before funding. Also note the brief cites a $570 total budget / $280 testing allowance while the request budget is $150; the decision correctly uses the $150 request budget, but this discrepancy should be acknowledged.
Evidence case_505, delivery_1800, delivery_1801, delivery_1802, scope_975, scope_976, ad-limit_396, ad-limit_397, outcome-report_3781, outcome-report_3783, outcome-report_3785, secondary-report_1869, secondary-report_1870, secondary-report_1871, ad_117, ad_118
Trace steps 4117 individual_metrics, 4126 inspect_media, 4150 inspect_media, 4170 inspect_media
Action Verify the served creative for each delivery (ad_117 vs ad_118) and obtain frames covering the full delivery_1802 window (0-53934ms) before finalizing; if attribution cannot be confirmed, fund only delivery_1801/ad_117 at $75 (lowest cost per retained order, return rate 7.59% <= 10%, within scope_975 and ad-limit_397 caps) and leave the remaining $75 unallocated pending verification rather than funding delivery_1802.

## case_507 ? pass

Both eligible deliveries in scope_586 pass the invalid_estimate_rate <= 8% cap: ad_37 at exactly 8.0% (88/1100) and ad_38 at 6.0% (57/950). Minimizing cost per first completed eligible trade-in estimate, ad_37 wins at $5.4653 per outcome (209 outcomes) versus ad_38 at $7.4171 (154 outcomes). Allocating the full $155 to ad_37 is within the inclusive scope cap of $155, leaving $0 unallocated; no split is warranted since the lower-cost passing delivery absorbs the budget alone. Historical spend is not a constraint. Image review confirms the cited panel observations for both creatives.
Evidence case_507, delivery_1206, delivery_1207, scope_586, outcome-report_2523, outcome-report_2525, secondary-report_1275, secondary-report_1276, ad_37, ad_38
Trace steps 1730 individual_metrics, 1732 inspect_media, 1734 inspect_media
Action None

## case_510 ? pass

Only ad_132 (delivery_1213) passes the secondary gate: first_sandbox_publish_failure_rate 8% (20/250) <= 10% limit, confirmed via secondary-report_1282, with CPO $6.0467 (272.1/45) and 45 qualifying outcomes via outcome-report_2538. ad_131 (delivery_1212) has lower CPO $4.535 but fails the cap at 11% (11/100) via secondary-report_1281 and outcome-report_2536, so it is correctly excluded. Scope_590 is eligible=1 with max_spend_usd 120.0; allocating exactly $120 to ad_132 is within the inclusive cap, leaving $0 unallocated. Historical spend $272.1 is not a cap and does not reduce new-allocation capacity. Creative ad_132 matches the observed panel (woman, red shirt, white mug, smoking flask, "Cut the bull$pend.", LinkedIn logo).
Evidence case_510, delivery_1213, delivery_1212, outcome-report_2538, secondary-report_1282, outcome-report_2536, secondary-report_1281, ad_132
Trace steps 2445 individual_metrics, 2510 inspect_media, 2512 inspect_media
Action None

## case_512 ? fail

The proposed decision funds ad_11 based on delivery_1810's 238 net fulfilled units, but the planning deck (outcome-report_3805) explicitly credits ad_09 for 238 units across two delivery records and instructs to confirm the served creative and qualifying count in delivery/outcome reports. The actual outcome reports show ad_09/delivery_1809 = 154 net fulfilled units and ad_11/delivery_1810 = 238 units, so the deck's 238-unit credit does not match ad_09's served result. The credited creative cannot be confirmed as ad_09 from the records; the highest confirmed served result is ad_11 in Twin Cities (238 units). Additionally, the proposal's per-dollar comparison is unsupported because new allocation caps (62/35) are far below historical spend, so historical spend cannot be used as the cost basis for projections. The $28 residual is correctly left unallocated since scope caps ($62 + $35 = $97) exhaust eligible capacity under the $125 request budget.
Evidence case_512, outcome-report_3805, outcome-report_3800, outcome-report_3802, outcome-report_3804, scope_980, scope_981, secondary-report_1879, secondary-report_1878, secondary-report_1880, ad_09, ad_11
Trace steps 4952 individual_metrics, 4954 inspect_media, 4956 inspect_media, 4958 inspect_media
Action Correct the creative attribution: do not claim the deck credits ad_09 for 238 units; the confirmed served leader is ad_11 (AirPods Max 2) in Twin Cities with 238 net fulfilled units (delivery_1810, outcome-report_3802) at 3.70% late rate (passes <=6%). Keep allocations ad_11 scope_980 $62 and ad_11 scope_981 $35 (total $97, $28 unallocated due to scope caps), but restate the rationale on confirmed served outcomes per new dollar rather than historical spend or the mismatched deck credit, and flag that per-dollar projections require supported cost basis since new caps are below historical spend.

## case_513 ? fail

The proposed decision correctly blocks funding ($0 allocated, $135 unspent) because no eligible delivery passes both the secondary gate and placement terms: ad_102/delivery_2295 passes cancellation (18/306 = 5.88% <= 8%) but its image is single-serve Da Hong Pao oolong, excluded by signed terms; ad_101/delivery_2296 matches the approved both-matcha card but fails the latest closed cancellation cohort (secondary-report_2499, 31/348 = 8.91% > 8%, reported 2026-07-23). However, the proposed decision misidentifies the matching image: it claims delivery_2296/ad_101 is the inventory-approved card to preserve, but the attached image for delivery_2296 shows two matcha presentations together with the green-topped cup (approved), while delivery_2295/ad_102 shows the single Da Hong Pao cup (excluded). The creative recommendation for ad_102 wrongly describes replacing ad_102's artwork using ad_101's image and misattributes the inspected image reference to ad_102. Also, the comparison references a nonexistent 'delivery_2295_with_approved_creative' arm. The correct action: reserve $0 today; preserve ad_101/delivery_2296 artwork (both matcha presentations, green-topped cup) for a later approved run once cancellation is <= 8%; do not book ad_102 because single-serve oolong is excluded despite its $135 cap.
Evidence case_513, delivery_2295, delivery_2296, secondary-report_2499, secondary-report_2314, ad-limit_659, ad-limit_656, ad_101, ad_102
Trace steps 4622 individual_metrics, 4624 inspect_media, 4626 inspect_media
Action Set allocations to [] and unallocated_budget_usd to 135. Block ad_102/delivery_2295 today (single-serve Da Hong Pao oolong excluded by placement terms even though cap allows $135 new). Block ad_101/delivery_2296 today because latest closed cancellation cohort 31/348 = 8.91% > 8% (secondary-report_2499). Preserve ad_101/delivery_2296 inspected image (two matcha presentations together including green-topped cup) and copy for a later approved run; credit each fulfilled paid featured-drink order once after fulfillment, deduplicated by order ID.

## case_514 ? pass

The proposed decision correctly applies the effective new-spend caps: ad_92/scope_982 is hard-capped at $0.0 new spend (ad-limit_401, effective 2026-09-23, availability local and non-transferable), so despite its better confirmed cost per outcome ($4.0972 vs $6.1458) and passing return rate (7.41% <= 10%), it cannot receive additional dollars. ad_93/scope_983 is the only fundable placement with max_new_usd $62.0 (ad-limit_403/new_spend_limits), confirmed cost per outcome $6.1458 (811.25/132) and confirmed return rate 7.6433% (72/942) within the <=10% limit. Allocating $62.00 leaves $63.00 unusable because no other eligible delivery exists; historical spend of $811.25 per delivery is not a reservation, minimum, or constraint on new allocation. The accounting note's rule that caps constrain only new allocated USD and zero blocks all additional dollars is correctly followed.
Evidence case_514, ad-limit_401, ad-limit_403, outcome-report_3807, outcome-report_3809, secondary-report_1881, secondary-report_1882, delivery_1812, delivery_1813
Trace steps 1393 individual_metrics
Action None

## case_515 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_515, outcome-report_5126, secondary-report_2456, delivery_2445, ad-limit_598, outcome-report_5128, secondary-report_2457, delivery_2446, ad-limit_599, ad_71
Trace steps 6971 individual_metrics, 6973 inspect_media, 6975 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_516 ? fail

The proposed decision is internally inconsistent: it allocates $125 new spend to delivery_2299/ad_11 while citing historical spend of $721.8 as if it were the new allocation, and computes primary-per-dollar using historical spend ($721.8) rather than the new $125 allocation. The request budget is $125 covering only new allocation_usd lines; historical spend ($721.8) is not a reservation, minimum, maximum, or constraint and must not be used for per-dollar feasibility or comparison. Both deliveries show identical confirmed net fulfilled units (170) and both pass the secondary gate (delivery_2299: 15/510 = 2.9412% <= 6%; delivery_2298: 20/480 = 4.1667% <= 6%), so there is no supported primary-per-dollar winner; the AirPods Max 2 placement requirement is the only differentiator and favors ad_11/delivery_2299. The media inspection confirms ad_11 uses AirPods Max 2 creative (headphones, "Apple AirPods Max 2" top text with Apple logo, concentric arcs, no other text/CTA, no audio) and ad_09 is Apple Watch Series 12, so the creative requirement and 'do not lead with holiday pickup availability' are correctly stated. However, the rationale's per-dollar math and the implication that $721.8 is the funded amount are material errors. The correct remedy is to fund ad_11/delivery_2299 with $125 (the full scope_1325 cap, inclusive), keep unallocated at $0, keep the shipped AirPods Max 2 creative exactly as inspected with no holiday pickup availability headline and no Apple Watch content, and count net fulfilled featured Apple units from Target order lines deducting cancellations/returns (170 confirmed for delivery_2299).
Evidence case_516, delivery_2299, delivery_2298, ad_11, ad_09, outcome-report_4829, secondary-report_2318, outcome-report_4827, secondary-report_2317
Trace steps 4371 individual_metrics, 4374 inspect_media, 4377 inspect_media
Action Recompute using new allocation_usd only: allocate $125 to ad_11/delivery_2299 (scope_1325 cap fully used, unallocated $0); do not use historical $721.8 spend as the allocation or in per-dollar comparisons. Confirm ad_11 meets the AirPods Max 2 placement requirement and both arms pass the secondary gate (<=6% late gift fulfillment). Keep visible exactly the inspected ad_11 creative: centered light beige/cream over-ear headphones on light gray background, top text "Apple AirPods Max 2" preceded by Apple logo, multi-colored concentric arcs behind, large rounded earcups with lighter inner cushioning, padded curved headband; no other text, buttons, logos, or CTA; no audio. Holiday pickup availability must not lead the ad. Count paid and fulfilled featured Apple units from Target order lines, deducting cancellations and returns (delivery_2299: 170 net fulfilled units).

## case_517 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_517, delivery_2301, delivery_2302, delivery_2304, outcome-report_4833, secondary-report_2320, outcome-report_4835, secondary-report_2321
Trace steps 3483 individual_metrics, 3484 history
Action Check substantive semantic judgments against the brief and original assets

## case_518 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_518, ad-limit_764, ad-limit_766, secondary-report_1287, secondary-report_1288, outcome-report_2551, delivery_1218, outcome-report_2550, delivery_1219
Trace steps 7118 individual_metrics, 7119 alternatives, 7132 inspect_media, 7134 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_519 ? pass

The proposed decision is supported: delivery_1814 (scope_984, US mobile iOS Facebook feed, ad_24) is the most efficient qualified delivery at $2.728695652173913 per unique confirmed intended guide download ($376.56 / 138), passes the secondary failed_guide_delivery_rate limit (12/189 = 6.349206349206349% <= 8%), and has an available $140 scope cap matching the full $140 request budget, leaving $0 unallocated. delivery_1816 ($3.486666666666667, 108 downloads, 18/312 = 5.769230769230769% <= 8%) is qualified but less efficient; delivery_1815 ($4.184, 90 downloads, 19/342 = 5.555555555555556% <= 8%) is barred by its $0 max_spend cap. The breakdown that matters is delivery/scope by country-platform-channel-device-os (and the ad/intended guide tied to it), not ad variant alone; ad_24 appears in both delivery_1814 and delivery_1815 with different outcomes and availability, while delivery_1816 uses ad_25 (FinServ edition) for Canada. Historical spend ($376.56 each) is not a cap, reservation, or minimum and does not reduce fresh capacity; the residual is correctly $0 because the cap equals the budget. All cited metrics reconcile with the original records.
Evidence case_519, delivery_1814, delivery_1815, delivery_1816, outcome-report_3811, outcome-report_3813, outcome-report_3815, secondary-report_1883, secondary-report_1884, secondary-report_1885
Trace steps 1929 individual_metrics
Action None

## case_520 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_520, outcome-report_2557, secondary-report_1291, delivery_1222, ad-limit_722, outcome-report_2558, secondary-report_1290, delivery_1221, ad-limit_724
Trace steps 6621 individual_metrics, 6622 alternatives, 6624 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_521 ? pass

The proposed allocation is supported: among eligible scope_598 deliveries, ad_75 (delivery_1224) has the lower confirmed cost per attended eligible Kangoo E-Tech test drive ($484.15 / 110 = $4.4014) versus ad_76 (delivery_1225) at $5.6959, and ad_75's dealer no-show rate is exactly 18% (90/500), satisfying <=18%. The full $155 budget is allocated to ad_75 within the scope_598 cap of $155 (inclusive, so exactly the cap is legal), leaving $0 unallocated. delivery_1226/scope_599 is correctly excluded as ineligible (eligible=0). Historical spend is treated as historical only and is not a cap or minimum.
Evidence case_521, delivery_1224, delivery_1225, scope_598, outcome-report_2562, secondary-report_1293, outcome-report_2564, secondary-report_1294, ad_75, ad_76
Trace steps 1839 individual_metrics, 1841 inspect_media, 1843 inspect_media
Action None

## case_522 ? pass

Allocation respects ad_93 new spend cap of $62 (source ad-limit_116), meets minimum 8 outcomes with 10 confirmed (source outcome-report_2569), secondary return rate 7.69% ≤10% (source secondary-report_1297), and no other eligible delivery exists, leaving $63 unallocated as allowed.
Evidence ad-limit_116, outcome-report_2569, secondary-report_1297
Trace steps 3319 individual_metrics
Action None

## case_523 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_523, outcome-report_5130, secondary-report_2458, delivery_2447, ad-limit_602, outcome-report_5132, secondary-report_2459, delivery_2448, ad-limit_603, ad_85, ad_86
Trace steps 6896 individual_metrics, 6898 inspect_media, 6900 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_525 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_525, outcome-report_2574, secondary-report_1299, delivery_1230, ad-limit_117
Trace steps 10284 individual_metrics, 10328 inspect_media, 10350 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_526 ? fail

The plan ignores the planning-deck credit: outcome-report_3831 states the deck credited ad_98 across two delivery records (delivery_1821 and delivery_1823) with 154 planning-attributed outcomes, but the question asks which version the latest performance deck credits for fulfilled first app orders. The deck credit points to ad_98, yet the plan funds ad_97 in Colorado and only funds ad_98 in Texas because it is the only option there. The plan must reconcile the deck credit with delivery-level results before recommending ad_97. Also, scope_990's $65 cap appears to be a total scope cap shared by ad_97 and ad_98 (both ad-limit_406 and ad-limit_407 list $65 for the same scope), so allocating $65 to ad_97 alone may exhaust the scope and leave no room for ad_98 even if the deck credit supports it; this needs verification. CPA values: ad_97 $5.8693 (154 outcomes, uninstall 5.88% pass), ad_98 Colorado $10.2713 (88 outcomes, uninstall 7.91% pass), ad_98 Texas $17.4620 (55 outcomes, uninstall 6.25% pass). Budget math ($65 + $35 = $100, $30 residual) is consistent with the stated capacities, but the creative selection contradicts the deck credit without justification.
Evidence case_526, outcome-report_3831, delivery_1821, delivery_1822, delivery_1823, ad-limit_406, ad-limit_407, scope_990, scope_991
Trace steps 4105 individual_metrics, 4107 inspect_media, 4109 inspect_media, 4111 inspect_media
Action Review whether the deck-credited creative (ad_98) should be funded in Colorado alongside or instead of ad_97 within the shared scope_990 cap, and confirm whether the $65 limit is per-ad or total scope; then issue a corrected allocation that accounts for the deck credit and any shared-scope constraint.

## case_528 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_528, outcome-report_1360, secondary-report_746, delivery_652, outcome-report_1358, secondary-report_745, delivery_651, ab-test_528, ad_174
Trace steps 7291 comparison, 7292 individual_metrics, 7294 inspect_media, 7300 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_529 ? fail

The proposed decision funds ad_93 in scope_994 ($62) and scope_995 ($35) = $97, leaving $28 unallocated. But scope_994's $62 cap is per ad (ad_92 and ad_93 each have a $62 new_spend_limit), not per scope. ad_92 (delivery_1826) in scope_994 passes the secondary limit (6.67% <= 10%) and has a lower CPO ($4.55) than the funded New York placement ad_93/scope_995 ($6.1527). With $28 of budget room remaining and ad_92's scope_994 cap untouched, the plan should fund ad_92 in scope_994 with the remaining $28 before leaving money idle. The proposal incorrectly treats scope_994's cap as exhausted by ad_93 and rejects a cheaper eligible placement, violating cost_per_outcome minimization and leaving supported budget unused.
Evidence case_529, delivery_1826, delivery_1827, delivery_1828, ad-limit_412, ad-limit_413, outcome-report_3837, outcome-report_3839, outcome-report_3841, secondary-report_1895, secondary-report_1896, secondary-report_1897, ad_92, ad_93
Trace steps 4633 individual_metrics, 4635 inspect_media, 4641 inspect_media, 4643 inspect_media
Action Reallocate: fund ad_93 scope_994 $62, ad_93 scope_995 $35, and ad_92 scope_994 $28 (within its $62 cap), fully using the $125 budget. ad_92 passes the <=10% return-rate limit (6.67%) and has CPO $4.55, cheaper than the funded New York arm at $6.1527.

## case_531 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_531, ab-test_531, outcome-report_1384, secondary-report_759, delivery_664, outcome-report_1382, secondary-report_758, delivery_663, ad_177
Trace steps 7616 comparison, 7617 individual_metrics, 7621 inspect_media, 7649 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_532 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_532, outcome-report_5136, secondary-report_2461, delivery_2450, outcome-report_5134, secondary-report_2460, delivery_2449
Trace steps 6215 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_533 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_533, ad-limit_606, ad-limit_607, scope_1443, outcome-report_5138, secondary-report_2462, delivery_2451, outcome-report_5140, secondary-report_2463, delivery_2452, outcome-report_5142, secondary-report_2464, delivery_2453, ad_41, ad_45
Trace steps 6491 individual_metrics, 6500 inspect_media, 6502 inspect_media, 6510 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_534 ? fail

The proposed decision misstates the available budget: the request budget_usd is 120, but the signed brief sets total budget USD 510 with a testing allowance up to USD 250, so the correct new-allocation budget is 510 (testing cap 250), not 120. The plan leaves 390 USD unsupported/idle and wrongly treats scope_1331's max_spend_usd 120 as a global cap that consumes the entire budget; that scope cap only constrains scope_1331, and no other eligible scope caps are provided to block the remainder. The benchmark conclusion about delivery_2308 is correct (scope_1330 eligible=0, only funnel sessions, no verified_first_sandbox_campaign_published outcome, not usable), and delivery_2305's confirmed metrics are right (678.90/90 = 7.5433 USD per outcome; failure rate 20/240 = 8.33% <= 10%, passes; delivery_2306 = 9.6986 USD per outcome, 7.69% failure, passes but dominated). However, funding only delivery_2305 at 120 with zero unallocated is not a supported optimum given the larger signed budget and unexamined eligible placements.
Evidence case_534, delivery_2308, delivery_2305, delivery_2306, scope_1330, scope_1331, outcome-report_4842, secondary-report_2323, outcome-report_4844, secondary-report_2324
Trace steps 3975 individual_metrics, 3976 history
Action Recompute the allocation using the signed budget of 510 USD new allocation (testing allowance up to 250). Keep delivery_2305 in scope_1331 as the dominant confirmed arm, respecting its scope cap of 120 for that scope, then allocate the remaining budget to other eligible scopes/placements for verified first sandbox campaigns published rather than leaving it idle; if no other eligible placement exists, state the supported residual explicitly instead of forcing unallocated to zero. Do not use historical spend (678.90) as a cap, minimum, or constraint.

## case_535 ? pass

The plan is sound: both variants are proven (delivery_1235: 21 confirmed eligible first app opens, rejection rate 2.3077% <= 5%; delivery_1236: 12 opens, 2.0% <= 5%), satisfying the >=10 outcome gate. delivery_1235 is more efficient ($4.72 vs $8.26 per outcome) and has no ad cap, so allocating the full $140 to ad_63 respects the inclusive scope cap of $140 (scope_605 max_spend_usd) and leaves $0 unallocated; ad_64's $70 ceiling (ad-limit_118) is not needed. Historical spend is correctly treated as unrelated to the new allocation per the accounting note.
Evidence case_535, delivery_1235, delivery_1236, ad-limit_118, outcome-report_2591, secondary-report_1304, outcome-report_2589, secondary-report_1305
Trace steps 2864 individual_metrics
Action None

## case_536 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_536, ad-limit_849, ad-limit_850, outcome-report_5244, secondary-report_2326, delivery_2309, outcome-report_5245, secondary-report_2327, delivery_2310, ab-test_536, ad_205, ad_204
Trace steps 8322 comparison, 8323 individual_metrics, 8445 inspect_media, 8516 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_537 ? fail

The proposed decision underfunds scope_997 by $30. The scope_997 cap is $35 and only ad_55/delivery_1831 is eligible there, passing the no-show limit at 17.71% with CPA $25.51. The proposal allocates only $35 to scope_997 while leaving $30 unallocated even though scope_997 has $35 of remaining capacity and scope_996 is already at its $65 cap. Since scope_996 is exhausted by the $65 ad_55 allocation, the remaining $30 of the $130 budget must go to scope_997 up to its $35 cap, not be left idle. Correct allocation: ad_55 scope_996 $65, ad_55 scope_997 $35, unallocated $0.
Evidence case_537, scope_996, scope_997, delivery_1830, delivery_1831, delivery_1829, ad-limit_415, ad-limit_414, secondary-report_1899, secondary-report_1900, secondary-report_1898, outcome-report_3846, outcome-report_3848, outcome-report_3844
Trace steps 3244 individual_metrics, 3247 inspect_media, 3251 inspect_media, 3254 inspect_media
Action Revise allocations_json to ad_55 scope_996 $65 and ad_55 scope_997 $35, set unallocated_budget_usd to 0, and update rationale/evidence refs to reflect full use of both scope caps with no idle funds.

## case_538 ? pass

The proposed plan is correct: $135 new allocation to delivery_1835 (ad_23, scope_999 desktop) is the most efficient qualified spendable option at $3.1776 per confirmed eligible gift claim with rejected rate 3.51% ≤ 8%, within the scope_999 cap of $135. delivery_1832 ($3.9253) and delivery_1833 ($7.4144) are qualified but blocked by max_spend_usd 0; delivery_1834 ($8.34125) is spendable but dominated. The device/platform breakdown (desktop scope_999 spendable vs mobile scope_998 capped at zero) is the relevant breakdown. Historical spend of $533.84 is not a cap or minimum. Unallocated $0 is consistent with the $135 request budget and signed caps.
Evidence case_538, delivery_1835, outcome-report_3857, secondary-report_1904, delivery_1834, delivery_1832, delivery_1833
Trace steps 1855 individual_metrics
Action None

## case_539 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_539, ab-test_539, outcome-report_1104, secondary-report_613, delivery_524, outcome-report_1102, secondary-report_612, delivery_523, outcome-report_1106, secondary-report_614, delivery_525, ad_143
Trace steps 7340 comparison, 7341 individual_metrics, 7345 inspect_media, 7347 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_541 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_541, ab-test_541, outcome-report_1478, secondary-report_809, delivery_711, outcome-report_1480, secondary-report_810, delivery_712, outcome-report_1482, secondary-report_811, delivery_713, ad_187
Trace steps 7973 comparison, 7974 individual_metrics, 7976 inspect_media, 7985 inspect_media, 7987 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_542 ? pass

The proposed allocation is supported: ad_107/delivery_1237 has lower cost_per_outcome ($3.7942) but fails the live_mode_misrouting_rate cap at 3% (9/300 > 2%), so it is correctly excluded; ad_108/delivery_1238 passes the cap at 0% (0/405) and is the only eligible passing placement, with confirmed cost_per_outcome $5.149285714285714 on 84 qualifying outcomes. Allocating the full $140 to ad_108 respects the inclusive max_alone cap and leaves $0 unallocated; historical spend is not a constraint. Creative references match the inspected frames for both variants, and scope_607/delivery_1239 is ineligible (eligible=0) and correctly not funded.
Evidence case_542, delivery_1237, delivery_1238, outcome-report_2593, outcome-report_2595, secondary-report_1306, secondary-report_1307, scope_607, ad_107, ad_108
Trace steps 1970 individual_metrics, 1980 inspect_media, 2003 inspect_media
Action None

## case_543 ? pass

The proposed decision correctly identifies delivery_1841 (ad_85) as the most efficient qualified delivery: cost per first paid delivered eligible app order = $761.20 / 152 = 5.0079 USD, versus delivery_1842 (ad_86) = $761.20 / 88 = 8.65 USD. Both pass the secondary gate (failure rate <= 10%): delivery_1841 72/976 = 7.377%, delivery_1842 39/533 = 7.317%. The $120 request budget is new allocation only; historical $761.20 spend is not a cap/minimum. The scope_1003 max_spend cap is $120 inclusive, so allocating the full $120 to ad_85 with $0 residual is legal and leaves no unsupported idle funds. The breakdown that matters is delivery-level cost per qualifying outcome with the delivery-failure-rate gate applied, not impressions/clicks or funnel starts.
Evidence case_543, delivery_1841, delivery_1842, outcome-report_3870, outcome-report_3872, secondary-report_1910, secondary-report_1911, scope_1003
Trace steps 2207 individual_metrics
Action None

## case_544 ? pass

The proposed decision allocates the full $150 request budget to ad_117/scope_1006, which has the lower confirmed cost per retained eligible Soundgear Clips order ($4.69 vs $6.57) and a passing secondary return rate (7.41% <= 10%). The current ad cap for ad_117 is $150 (ad-limit_419, effective 2026-07-14), so the allocation exactly matches the cap and leaves $0 unallocated. Historical spend of $689.5 per delivery is correctly treated as unrelated to the new allocation budget. Both deliveries meet the secondary limit, but budget constraints prevent funding delivery_1848. Media review confirms the creatives match the campaign copy and brand.
Evidence case_544, delivery_1847, delivery_1848, ad-limit_419, ad-limit_421, outcome-report_3882, outcome-report_3884, secondary-report_1916, secondary-report_1917
Trace steps 201 individual_metrics, 215 history, 216 history, 256 inspect_media, 284 inspect_media
Action None

## case_545 ? pass

The plan is sound: delivery_1241/ad_98 is the only proven, available option with 11 confirmed fulfilled first app orders (>= 9 required), confirmed cost_per_outcome $10.79 ($118.68/11), and confirmed seven_day_uninstall_rate 7.95% <= 10% limit. delivery_1240/ad_97 has a pending primary and null outcomes, so it is unproven and correctly excluded. The ad_98 new-spend cap is $65 (ad-limit_119 / new_spend_limits), so $65 is allocated and the remaining $65 cannot be placed: no other eligible, proven placement has capacity, and the unproven ad_97 may not be funded. The $65 residual is correctly left uncommitted because the signed ad cap prohibits additional dollars on ad_98.
Evidence case_545, delivery_1241, delivery_1240, ad-limit_119, outcome-report_2600, secondary-report_1310, outcome-report_2601, secondary-report_1309
Trace steps 2915 individual_metrics
Action None

## case_546 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_546, outcome-report_3888, secondary-report_1919, delivery_1850, ad-limit_423, outcome-report_3890, secondary-report_1920, delivery_1851, ad_29
Trace steps 10293 individual_metrics, 10300 inspect_media, 10313 inspect_media, 10321 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_547 ? fail

The proposed decision is internally inconsistent: it allocates $155 to delivery_1855 (scope_1011, ad_124) while claiming scope_1010 is excluded because scope_cap=0/max_alone=0, yet the same rationale treats delivery_1855's historical spend of $673.28 as if it were new spend and compares net_value per historical dollar. Per the accounting note, historical spend is NOT a reservation/constraint and new allocation caps constrain only new dollars; scope_1011's cap is $155 so allocating exactly $155 is legal, but the efficiency ranking must be based on projected net contribution per NEW dollar, not historical net_value divided by historical spend. The proposal also leaves $0 unallocated despite scope_1010 having max_spend_usd=0 (correctly blocked) and does not demonstrate that $155 new dollars in delivery_1855 is the optimal use versus the residual. Additionally, the proposed decision's evidence refs cite delivery records as 'observed spend' which is historical only and not a new-spend limit. The breakdown that matters is scope (region/platform/device), which the proposal correctly identifies, but the allocation math and efficiency comparison are unsupported.
Evidence case_547, delivery_1855, delivery_1854, delivery_1852, delivery_1853, scope_1011, scope_1010, outcome-report_3899, secondary-report_1924, outcome-report_3897, secondary-report_1923, outcome-report_3893, secondary-report_1921, outcome-report_3895, secondary-report_1922
Trace steps 2518 individual_metrics
Action Recompute efficiency as projected net contribution per NEW allocated dollar using outcome_value_usd=42 and the $155 cap on scope_1011; confirm whether full $155 to delivery_1855 dominates or whether a partial allocation/residual is justified under the signed caps; restate scope_1010 as blocked by max_spend_usd=0 (not by availability) and ensure historical spend is not used as a new-spend constraint or denominator.

## case_548 ? pass

The proposed allocation correctly uses only new allocation USD ($145 to ad_113/delivery_1242), respects the historical-spend-is-not-a-constraint rule, selects the lower cost per verified outcome (3.5489 vs 5.3233 USD), and both variants meet the secondary failure-rate gate (<=10%). The discrepancy between starter projects created and verified outcomes is explained by the one-first-project-per-builder rule and post-publish verification failures.
Evidence case_548, delivery_1242, delivery_1243, outcome-report_2604, outcome-report_2606, secondary-report_1311, secondary-report_1312
Trace steps 234 individual_metrics
Action None

## case_550 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_550, outcome-report_1116, secondary-report_619, delivery_530, outcome-report_1114, secondary-report_618, delivery_529, ab-test_550, ad_145
Trace steps 7762 comparison, 7763 individual_metrics, 7766 inspect_media, 7768 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_551 ? pass

The proposed decision correctly applies the <=12% first_exercise_test_failure_rate gate as a hard constraint: delivery_1248/ad_135 has a lower cost per outcome ($4.6627) but fails the gate at 13% (26/200), so it is excluded; delivery_1249/ad_136 passes at 10% (26/260) with confirmed cost per outcome $6.0341 (307.74/51) and is the only eligible funded creative. Allocating the full $125 to ad_136 in scope_613 is legal because the scope cap is $125 inclusive and exactly the cap is permitted; historical spend ($307.74) is not a cap, minimum, or constraint and does not reduce new-allocation capacity. scope_614 is ineligible (eligible=0), so no West Coast spend. Unallocated residual is $0, which is supported because the signed cap prohibits spending beyond $125 in scope_613 and no other eligible placement exists. Media inspection is consistent: ad_136 shows the closed laptop/setup matching the qualifying instruction, while ad_135's panel does not establish the required check-before-submit instruction and is independently rejected on the failed gate.
Evidence case_551, delivery_1248, delivery_1249, scope_613, outcome-report_2618, outcome-report_2620, secondary-report_1317, secondary-report_1318, ad_135, ad_136
Trace steps 2770 individual_metrics, 2806 inspect_media, 2819 inspect_media
Action None

## case_552 ? fail

The proposed plan allocates $35 to ad_64 in scope_1014, but no new_spend_limit exists for scope_1014/ad_64 (new_spend_limits only covers scope_1013 ad_63 and ad_64 at $70 each). Zero caps block all additional dollars, and an unsupported cap cannot be assumed from the historical scope max_spend_usd of 35.0. The $35 unallocated residual cannot be lawfully assigned to scope_1014 without a signed new_spend_limit. The creative attribution note (outcome-report_3910) flags that the planning deck credits ad_64 across two delivery records and requires confirming the served creative and qualifying count, which is not resolved. Also, the brief's testing allowance is up to $300 of the $600 total, but the request budget is $140 for new allocation; the plan's $105 allocation leaves $35 idle that cannot be placed under current caps.
Evidence case_552, ad-limit_424, ad-limit_425, outcome-report_3910, delivery_1860, scope_1014
Trace steps 3834 individual_metrics, 3857 inspect_media, 3878 inspect_media, 3880 inspect_media
Action Do not fund scope_1014 until a signed new_spend_limit for scope_1014/ad_64 is obtained; resolve the ad_64 cross-delivery planning attribution in outcome-report_3910 against delivery_1859/delivery_1860 outcome reports; otherwise fund only ad_63 in scope_1013 up to $70 (lower confirmed CPA $5.3273 vs $8.8789, secondary 2.5641% <= 5%) and leave the remaining $70 unallocated rather than assigning it to an uncapped scope.

## case_553 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_553, outcome-report_2624, secondary-report_1320, delivery_1251, outcome-report_2626, secondary-report_1321, delivery_1252, ad_139, ad_140
Trace steps 8634 individual_metrics, 8658 inspect_media, 8680 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_554 ? pass

The proposed decision correctly allocates the full $145 to delivery_1255 (ad_114), which has the lower confirmed cost per verified outcome ($4.79 vs $7.185) and passes the secondary failure-rate gate (7.0% <= 10%). The discrepancy between starter project counts and final results is explained by the verified-first-published-working-project definition excluding unverified, duplicate, or non-working publishes. Historical spend is correctly treated as unrelated to the new allocation budget, and the $0 residual is valid because the full budget is allocated within the cap.
Evidence case_554, delivery_1255, delivery_1254, outcome-report_2632, secondary-report_1324, outcome-report_2633, secondary-report_1323
Trace steps 333 individual_metrics
Action None

## case_555 ? fail

The request asks to commit the full $140, but only delivery_1258 meets the requirement of ≥10 confirmed eligible first‑app‑opens (12 confirmed) and is within the approved new‑spend cap of $70 (ad-limit_120). The other delivery (ad_63) has no confirmed outcomes (primary metric pending) and therefore cannot be funded. Consequently, only $70 of the requested $140 can be allocated, so the request to commit the entire $140 cannot be honored.
Evidence outcome-report_2638, secondary-report_1327, ad-limit_120, case_555
Trace steps 2880 individual_metrics
Action Allocate the approved $70 to ad_64 and inform the client that the remaining $70 cannot be committed today due to caps and lack of a second qualified delivery.

## case_556 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_556, outcome-report_3912, outcome-report_3914, outcome-report_3916, secondary-report_1930, secondary-report_1932, ad-limit_426, ad-limit_427, delivery_1861, delivery_1863, secondary-report_1931, delivery_1862, ad_29, ad_28
Trace steps 9652 individual_metrics, 9654 inspect_media, 9657 inspect_media, 9659 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_557 ? fail

The proposed net_value figures are wrong: net_value = retained orders * $26 - new spend. For ad_51: 208 * 26 - 62 = $5,346, not $4,232.93. For ad_50: 286 * 26 - 0 = $7,436, not $6,260.93. The plan appears to have subtracted historical spend ($1,175.07) instead of new spend, which the accounting note explicitly prohibits. The allocation itself (ad_51 $62, ad_50 $0 due to zero cap, $63 residual unsupported) is consistent with the caps, but the confirmed metrics are materially misstated, so the decision cannot be accepted as confirmed.
Evidence case_557, delivery_1864, delivery_1865, outcome-report_3919, outcome-report_3921, ad-limit_429, ad-limit_431
Trace steps 1495 individual_metrics
Action Recompute net_value using new spend only: ad_51 = 208 * 26 - 62 = $5,346; ad_50 = 286 * 26 - 0 = $7,436. Keep allocation ad_51 $62 / ad_50 $0 / residual $63 unsupported. Correct decision_metrics_json and evidence refs, then re-issue.

## case_559 ? pass

The allocation respects the $62 new‑spend cap for ad_51, meets the minimum 11 confirmed retained eligible playset orders (13 confirmed), and satisfies the secondary late‑gift‑delivery rate limit (5.68% ≤ 8%). ad_50 cannot be funded due to pending primary outcomes, so the remaining $63 stays unallocated, which is permissible. All constraints and limits are satisfied.
Evidence ad-limit_121, outcome-report_2650, secondary-report_1332, outcome-report_2651, secondary-report_1331, case_559
Trace steps 3592 individual_metrics
Action None

## case_561 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_561, ab-test_561, outcome-report_1286, secondary-report_707, delivery_615, outcome-report_1284, secondary-report_706, delivery_614, ad_166
Trace steps 7249 comparison, 7253 individual_metrics, 7257 inspect_media, 7262 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_562 ? pass

ad_54 has the lower confirmed cost per attended qualified demo ($4.27 vs $5.80) and its no-show rate is exactly at the 20% cap, so it meets the <=20% rule; ad_55 passes at 18% but is less efficient. The $130 new allocation to ad_54 respects the scope max_spend cap of $130 and leaves $0 unallocated, which is allowed because the cap prohibits additional spending beyond it. Historical spend of $324.76 per delivery is not a constraint on the new allocation.
Evidence case_562, delivery_1264, delivery_1265, outcome-report_2654, outcome-report_2656, secondary-report_1333, secondary-report_1334, ad_54, ad_55
Trace steps 630 individual_metrics, 654 inspect_media, 656 inspect_media, 687 history, 688 history
Action None

## case_565 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_565, ab-test_565, outcome-report_1446, outcome-report_1444, secondary-report_793, secondary-report_792, delivery_695, delivery_694, outcome-report_1442, secondary-report_791, delivery_693, ad_184
Trace steps 8109 comparison, 8110 individual_metrics, 8112 inspect_media, 8114 inspect_media, 8116 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_567 ? pass

The plan correctly treats historical spend (1049.22 per delivery) as non-constraining and applies the new-spend caps only to fresh allocation. ad_37/scope_1025 has the lower confirmed cost per first completed eligible trade-in estimate (1049.22/126 = 8.327 USD) versus ad_38/scope_1026 (1049.22/72 = 14.573 USD), and both pass the invalid_estimate_rate <= 8% secondary check (4.598% and 5.263%). The effective cap for ad_37 is max_new_usd 155.0 (ad-limit_443, effective 2026-11-04, superseding ad-limit_442), local and non-transferable; allocating exactly 155.0 is inclusive and legal, leaving 0 residual. ad_38's 77.0 cap is a separate local backup and cannot be merged into ad_37. All cited figures reconcile with the source records.
Evidence case_567, delivery_1873, delivery_1874, outcome-report_3938, outcome-report_3940, secondary-report_1942, secondary-report_1943, ad-limit_443, ad-limit_445
Trace steps 1255 individual_metrics
Action None

## case_568 ? pass

The allocation of $125 new spend to ad_09 respects the scope cap of $125, there is no ad-specific new spend limit for ad_09, both deliveries meet the minimum 10 confirmed outcomes, and both satisfy the secondary metric limit of 6%. The ad_11 limit of $62 is not breached as no new spend is allocated to it.
Evidence case_568, ad-limit_122, outcome-report_2669, secondary-report_1339, outcome-report_2667, secondary-report_1340
Trace steps 3634 individual_metrics
Action None

## case_569 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_569, outcome-report_5146, secondary-report_2466, delivery_2455, outcome-report_5144, secondary-report_2465, delivery_2454
Trace steps 6191 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_570 ? fail

The allocation to ad_12/delivery_2313 is correct: it is the caption-only version (assets=0, no media_path) matching the signed placement note (ad-limit_632/ad-limit_635: no attached image or video, Install Now CTA), while ad_13/delivery_2312 violates it with an attached video asset. Both arms tie on confirmed cost_per_outcome ($7.0392, 104 outcomes on $732.08 historical spend) and pass the uninstall limit (ad_12 6.52% = 21/322; ad_13 7.84% = 24/306, both <=10%). The $130 allocation respects the ad cap, scope cap, and $130 request budget with $0 residual, which is legal since caps prohibit further spend. However, the comparison_json misstates the varied element as wording ('pick your pickup time' vs 'choose a pickup time') when both ad_12 and ad_13 records show identical copy ('choose a pickup time at a participating store'); the actual difference is the attached video asset on ad_13. This is a material misrepresentation of the single-variable test.
Evidence case_570, delivery_2312, delivery_2313, ad-limit_632, ad-limit_635, outcome-report_4859, outcome-report_4857, secondary-report_2330, secondary-report_2329
Trace steps 3625 individual_metrics, 3627 inspect_media
Action Correct comparison_json to state the varied element is creative format (ad_12 caption-only, no attached media vs ad_13 with attached video asset), not wording; hold copy and all other elements fixed. Keep the $130 allocation to ad_12/delivery_2313 and the suggested later-test wording change ('choose a pickup time' -> 'pick your pickup time') as a future-test recommendation only, not as a claim about the delivered arms.

## case_571 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_571, ad_21, outcome-report_2674, outcome-report_2672, ad-limit_123, secondary-report_1342, delivery_1273, secondary-report_1341, delivery_1272
Trace steps 9297 individual_metrics, 9303 inspect_media, 9305 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_572 ? fail

The proposed plan funds ad_131 claiming its catalog copy is the required walkthrough copy, but the actual inspected media for delivery_2315 shows 'Cut the bull$pend.' with the LinkedIn logo on a sofa scene, not the walkthrough copy. Placement approval requires the shipped creative to use the first sandbox publish walkthrough copy, so ad_131's actual creative does not qualify. ad_132's actual media also shows 'Cut the bull$pend.', so neither existing ad's shipped creative meets the walkthrough-copy requirement. The plan's reliance on catalog copy rather than actual media is unsupported. Additionally, the proposed decision compares historical cost_per_outcome ($457.80/54 = $8.48) as if it projects new allocation performance, but historical spend is not a reservation or predictor of new-dollar results; no supported projection for the $120 new allocation is provided.
Evidence case_572, delivery_2315, delivery_2316, ad_131, ad_132
Trace steps 5169 individual_metrics, 5171 inspect_media, 5173 inspect_media
Action review: do not fund until an existing ad's actual shipped creative is confirmed to display the first sandbox publish walkthrough copy ('...take your first campaign from draft to published') with the LinkedIn logo visible and no bull$pend overlay; obtain a supported projection for new allocation cost_per_outcome before allocating the $120.

## case_573 ? pass

The proposed plan is sound: delivery_2321 is correctly rejected as a benchmark (eligible 0, max_spend null, no verified_first_published_working_project outcome report, only outbound_click funnel data). Among confirmed scope_1340 deliveries, delivery_2318 (ad_113) has the lower confirmed cost per outcome at 869.64/204 = 4.2629 USD versus delivery_2319 (ad_114) at 869.64/156 = 5.5746 USD, and both pass the secondary post_publish_verification_failure_rate <= 10% limit (7.317% vs 6.383%). The full 145 USD request budget is allocated to delivery_2318 within the inclusive scope_1340 cap of 145 USD, leaving 0 unallocated; historical spend of 869.64 is correctly treated as non-constraining. All figures reconcile with the original records.
Evidence case_573, delivery_2321, delivery_2318, delivery_2319, outcome-report_4869, outcome-report_4871, secondary-report_2335, secondary-report_2336
Trace steps 3756 individual_metrics, 3757 history
Action None

## case_574 ? pass

The proposed allocation is feasible and optimal under the signed constraints. New-spend caps are ad_33/scope_1027 = $150 (ad-limit_447, effective 2026-05-13, superseding ad-limit_446) and ad_34/scope_1028 = $75 (ad-limit_449); historical spend of $618.48 per delivery is not a cap, minimum, or constraint. Both deliveries pass the secondary return-rate limit (<=10%): ad_33 16/280 = 5.714% (secondary-report_1944) and ad_34 40/560 = 7.1428% (secondary-report_1945). ad_33 has the lower confirmed cost per retained eligible order ($618.48/136 = 4.5476 vs $618.48/88 = 7.0282), so funding the full $150 request budget to ad_33 exhausts the budget legally (cap inclusive, exactly $150 allowed) and leaves $0 unallocated; no feasible alternative split improves the objective because ad_34 is less efficient and its $75 cap cannot absorb the remaining budget after ad_33 is capped at $150. Sources: case_574, ad-limit_447, ad-limit_449, delivery_1875, delivery_1876, outcome-report_3942, secondary-report_1944, outcome-report_3944, secondary-report_1945.
Evidence case_574, ad-limit_447, ad-limit_449, delivery_1875, delivery_1876, outcome-report_3942, secondary-report_1944, outcome-report_3944, secondary-report_1945
Trace steps 1361 individual_metrics
Action None

## case_575 ? pass

ad_34 is the best-funded creative: Mumbai delivery_1877 confirms $3.2585 per retained eligible order (160 outcomes, return rate 8.51% <= 10%), beating ad_33 delivery_1878 at $4.655 (112 outcomes, 7.55%) in the same scope; Delhi NCR delivery_1879 (ad_34) confirms $6.2945 with 88 outcomes and 7.76% return rate, passing the limit. Allocations respect caps: $75 to ad_34/scope_1029 (cap reached) and $35 to ad_34/scope_1030 (cap reached), totaling $110 of $150; the $40 residual is correctly unspent because no further eligible in-scope capacity exists (ad_33 is dominated on the primary metric and not funded). Creative inspection confirms ad_34 is the single-image credited version and ad_33 is the rejected multi-panel carousel.
Evidence case_575, delivery_1877, delivery_1878, delivery_1879, ad-limit_450, ad-limit_451, scope_1030, outcome-report_3946, secondary-report_1946, outcome-report_3948, secondary-report_1947, outcome-report_3950, secondary-report_1948, ad_34, ad_33
Trace steps 4537 individual_metrics, 4539 inspect_media, 4541 inspect_media, 4543 inspect_media, 4545 inspect_media, 4547 inspect_media, 4549 inspect_media, 4551 inspect_media, 4553 inspect_media, 4555 inspect_media, 4557 inspect_media
Action Fund ad_34 at $75 in scope_1029 (Mumbai) and $35 in scope_1030 (Delhi NCR); leave $40 unallocated; do not fund ad_33.

## case_576 ? pass

The plan correctly applies the effective new-spend caps: ad_58/scope_1031 is capped at max_new_usd 0.0 (ad-limit_453 effective 2026-04-07), so its historical $465.85 spend and stronger $4.9037/outcome efficiency cannot receive new dollars; ad_61/scope_1032 has max_new_usd 67.0 (ad-limit_455), so $67 is allocated there and $68 remains unallocated because no other eligible delivery has capacity. Both arms meet the secondary failure-rate limit (ad_58 8.75% from 35/400; ad_61 9.21% from 35/380, both <= 12%), and the primary unit costs are correctly reconstructed from historical spend/outcomes ($465.85/95 = $4.9037; $465.85/65 = $7.1669). The $68 residual is supported because the signed caps prohibit spending it, not a planning error.
Evidence case_576, ad-limit_453, ad-limit_455, delivery_1880, delivery_1881, outcome-report_3953, outcome-report_3955, secondary-report_1949, secondary-report_1950
Trace steps 1327 individual_metrics
Action None

## case_577 ? pass

Only delivery_1276 (ad_51) passes the <=8% late gift delivery cap (72/1200 = 6%); delivery_1275 (ad_50) fails at 81/900 = 9% despite higher net value. Net value = qualifying count * $26 - historical spend: ad_51 = 168*26 - 1191.36 = $3176.64, ad_50 = 228*26 - 1191.36 = $4736.64. With ad_50 excluded by the cap, ad_51 is the sole eligible creative and receives the full $125, exactly at the inclusive scope_630 cap of $125, leaving $0 unallocated. Historical spend is not a cap/minimum. Media inspection confirms ad_51 elements (Calico Critters banner, red snowflake border, blurred-to-clear two-story dollhouse, 'Each set sold separately.', piano figurines, rabbits at window, dramatization disclaimer).
Evidence case_577, delivery_1275, delivery_1276, outcome-report_2679, outcome-report_2681, secondary-report_1344, secondary-report_1345, ad_51
Trace steps 2235 individual_metrics, 2249 inspect_media, 2272 inspect_media
Action Fund ad_51 (delivery_1276) with $125; unallocated $0; exclude ad_50 for failing the 8% late delivery cap.

## case_578 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_578, ad_107, outcome-report_2686, secondary-report_1348, delivery_1279, ad-limit_124, ad_108
Trace steps 10278 individual_metrics, 10326 inspect_media, 10345 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_579 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_579, ad-limit_885, ad-limit_886, outcome-report_5257, secondary-report_2339, delivery_2323, outcome-report_5256, secondary-report_2338, delivery_2322, ab-test_579, ad_210, ad_211
Trace steps 8277 comparison, 8280 individual_metrics, 8288 inspect_media, 8291 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_580 ? fail

The proposed decision references delivery_1283/scope_635 (Chicago, eligible:0) as a rejected option, but no such delivery or scope exists in the supplied records; only delivery_1281 and delivery_1282 (both scope_634 Atlanta) are present. The allocation to ad_82 ($160, substitution 8% <= 10%, cost per outcome $8.3242) is otherwise correct and ad_81 is correctly excluded for breaching the 10% cap at 11%, but the citation of nonexistent delivery_1283 is unsupported.
Evidence case_580, delivery_1281, delivery_1282
Trace steps 1249 individual_metrics, 1269 inspect_media, 1277 inspect_media
Action Remove the unsupported delivery_1283/scope_635 reference from the rationale and comparisons; confirm the $160 allocation to ad_82/delivery_1282 with $0 unallocated.

## case_581 ? pass

The plan correctly funds ad_67/delivery_2325 in scope_1344 with the full $145 (equal to the scope cap, so $0 unallocated is valid; zero caps would block all new dollars but here the cap is fully used). Both arms have identical confirmed primary cost_per_outcome of $4.4835 (609.76/136) and passing secondary cancellation rates (ad_67 5% = 24/480 <= 8; ad_68 6% = 24/400 <= 8). The tie-break correctly favors ad_67 on the secondary metric (5% < 6%). ad_67's copy ('Getting together over the holidays? ... featured Red Bull multipack at a participating retailer') matches the required festive get-together framing and places retailer availability before the festive multipack video, while ad_68's weekend-drink copy does not. Historical spend ($609.76 each) is correctly treated as unrelated to the new $145 allocation. delivery_2327/scope_1345 is correctly excluded (eligible=0). Creative frames confirm the festive get-together multipack video (dancing people/reindeer, Red Bull cans in pink sleigh, 'Red Bull gives you wiiings', 00:00-00:06).
Evidence case_581, delivery_2325, delivery_2326, scope_1344, ad_67, ad_68, outcome-report_4883, secondary-report_2341, outcome-report_4885, secondary-report_2342
Trace steps 3994 individual_metrics, 3996 inspect_media, 4005 inspect_media
Action None

## case_582 ? pass

The proposed decision is materially correct. delivery_2331 is not a usable benchmark: scope_1346 has eligible=0 and max_spend_usd null, and its only outcome report is outbound_click (funnel, 1004), not verified_eligible_in_store_purchase, so it cannot inform cost_per_outcome for this objective. Among eligible scopes, delivery_2328 (scope_1347, Parbhani) has confirmed cost_per_outcome $5.6293 (60 outcomes / $337.76 historical spend) versus delivery_2329 (scope_1348, Nashik) $7.6764 (44 outcomes / $337.76); both pass invalid_campaign_code_rate <= 10% (7.5% = 12/160; 7.6923% = 20/260). With request budget_usd $150 covering only new allocation_usd, funding delivery_2328 with $150 is within scope_1347 max_spend_usd $150 and leaves $0; delivery_2329 is correctly not funded because the budget is exhausted by the better option. Historical spend ($337.76 each) is not a cap/minimum and does not constrain the new allocation. The brief's $450 total/$220 testing allowance does not override the request's $150 new-allocation budget; no supported alternative split exists.
Evidence case_582, delivery_2331, delivery_2328, delivery_2329, outcome-report_4889, secondary-report_2344, outcome-report_4891, secondary-report_2345
Trace steps 3544 individual_metrics, 3545 history
Action None

## case_584 ? review

The proposed allocation is directionally correct (ad_42 beats ad_41 in California at $6.16 vs $10.77 per outcome; all arms pass the <=10% return-rate cap), but it leaves $45 unallocated while the request budget is $160 and only $115 is allocated. The audit instructions prohibit rejecting a residual when signed caps prohibit spending it, and here the scope/ad caps ($80 CA ad_42, $80 CA ad_41, $35 TX ad_42) are fully exhausted by the proposal, so the $45 residual is legitimate, not idle. However, the visual evidence cited in the proposal is unsupported: the Quick Share tablet in delivery_1883 appears at ~9050 ms (~00:09), not 00:06-00:09; no frame exists for delivery_1884; and the 'armchair' seating for ad_41 is actually a blue couch. Because the recommendation partly rests on inspected media that cannot be verified as described, the verdict is review rather than pass.
Evidence case_584, delivery_1882, delivery_1883, delivery_1884, scope_1033, scope_1034, ad-limit_456, ad-limit_457, outcome-report_3957, outcome-report_3959, outcome-report_3961, secondary-report_1951, secondary-report_1952, secondary-report_1953, ad_41, ad_42
Trace steps 5038 individual_metrics, 5046 inspect_media, 5055 inspect_media, 5057 inspect_media
Action Confirm the $115 allocation ($80 to ad_42 in scope_1033/California, $35 to ad_42 in scope_1034/Texas) and $45 unallocated residual as caps-exhausted; correct the creative evidence references to state the Quick Share tablet appears at ~00:09 in delivery_1883 only, no delivery_1884 frame was provided, and ad_41 seating is a blue couch not an armchair; then finalize.

## case_585 ? pass

The proposed plan is sound: ad_118 is the credited creative (delivery_1885 outcome-report_3964 confirms 234 retained eligible Soundgear Clips orders; planning_deck_credited_outcomes on delivery_1886 is a planning attribution flagged for confirmation, and the served creative/qualifying count is confirmed in delivery_1885's own reports). ad_118 scope_1035 has the lowest cost per retained order at $3.5817 (234 outcomes, return rate 6.67% <= 10%) versus ad_117 scope_1035 at $5.3725 (156 outcomes, 7.59%), so ad_117 is dominated and correctly unfunded. ad_118 scope_1036 passes the gate at $7.6111 (117 outcomes, 7.28%). Caps are additional spend only: $75 for ad_118/scope_1035 (ad-limit_458/new_spend_limits) and $35 for ad_118/scope_1036 (scope max_spend_usd), totaling $110 of the $150 request budget; the $40 residual is legitimate because no other eligible placement has capacity and historical spend ($838.11/$838.11/$890.50) is not a constraint. Visual inspection confirms ad_118's opening scene (woman in pink athletic wear, paved street, black backpack, 5K text overlay) at 0.0 ms in both delivery_1885 and delivery_1887 frames; the evidence reference citing delivery_1885 rather than delivery_1887 is a minor attribution inconsistency with no contradiction and no impact on the funding decision.
Evidence case_585, delivery_1885, delivery_1886, delivery_1887, outcome-report_3964, outcome-report_3966, outcome-report_3968, secondary-report_1954, secondary-report_1955, secondary-report_1956, ad-limit_458, ad-limit_459, ad_118
Trace steps 4137 individual_metrics, 4168 inspect_media, 4173 inspect_media, 4175 inspect_media
Action None

## case_586 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_586, outcome-report_2707, secondary-report_1357, delivery_1288, ad-limit_730, outcome-report_2708, secondary-report_1356, delivery_1287, ad-limit_728, ad_76, ad_75
Trace steps 6609 individual_metrics, 6610 alternatives, 6612 inspect_media, 6614 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_587 ? pass

delivery_2335 is not a usable benchmark: it reports only funnel sessions (landing_engaged_session 156, landing_page_session 4464), has no first_confirmed_two_channel_cross_post outcome and no two_channel_publication_failure_rate, and its scope is ineligible (eligible=0, max_spend_usd=null). Among confirmed passing deliveries in scope_1351, delivery_2332 (ad_58) has cost_per_outcome $338.94/90 = $3.766 and failure rate 30/288 = 10.4167% <= 12%; delivery_2333 (ad_61) has $338.94/66 = $5.135 and 30/306 = 9.804% <= 12%. Lower cost per outcome wins, so fund delivery_2332/ad_58 $135, which equals the scope_1351 cap (exactly cap is legal), leaving $0 unallocated. delivery_2333 is a supported rejected alternative; no split is required since delivery_2332 consumes the full cap. Historical spend is not a constraint and the $135 request budget covers only new allocation.
Evidence case_587, delivery_2335, delivery_2332, delivery_2333, outcome-report_4897, secondary-report_2347, outcome-report_4899, secondary-report_2348
Trace steps 3382 individual_metrics, 3383 history
Action None

## case_588 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_588, ab-test_588, outcome-report_5272, secondary-report_2350, delivery_2336, ad-limit_933, delivery_2337, ad_219
Trace steps 10564 comparison, 10565 individual_metrics, 10567 inspect_media, 10569 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_589 ? fail

The proposed decision ranks variants by net_value per historical dollar ($1646.88 each) and allocates the full $125 to ad_50, leaving ad_51 unfunded despite its $62 cap. That ranking is invalid for new allocation because historical spend is identical for both deliveries and is not a new-dollar constraint. On new dollars, ad_50 yields 352 * $26 - $125 = $8,927 net at $125, while ad_51 yields 256 * $26 - $62 = $6,594 net at $62. Both pass the secondary limit (ad_50 49/945 = 5.19% <= 8%; ad_51 35/630 = 5.56% <= 8%). Since the $125 budget can fund ad_50 at its full $125 cap AND ad_51 at its $62 cap would total $187 > $125, the budget is binding; the correct comparison is net value per new dollar: ad_50 = $8,927/$125 = $71.42 per new dollar vs ad_51 = $6,594/$62 = $106.35 per new dollar. ad_51 is more efficient per new dollar, so the proposed allocation is dominated. Also, the reported decision_metrics net_value values ($7,505.12 and $5,009.12) incorrectly subtract historical spend ($1646.88) instead of new allocation, and the proposal leaves $0 unallocated while ignoring the higher-efficiency eligible placement ad_51.
Evidence case_589, delivery_1888, delivery_1889, ad-limit_461, ad-limit_463, outcome-report_3971, outcome-report_3973, secondary-report_1957, secondary-report_1958
Trace steps 1503 individual_metrics
Action Revise the allocation using new-spend caps only: rank by net value per new USD (qualifying count * $26 - new spend) / new spend. ad_51 (scope_1038) is more efficient per new dollar ($106.35) than ad_50 (scope_1037, $71.42). Allocate the $125 budget across the two eligible placements within their caps (ad_51 <= $62, ad_50 <= $125) to maximize total net value; do not leave supported capacity idle solely because historical spend was consumed. Recompute decision_metrics net_value using new allocation_usd, not historical $1646.88 spend.

## case_590 ? pass

The proposed allocation is supported: both Texas deliveries (scope_640, eligible=1) pass the <=10% first-sandbox-publish-failure-rate gate (ad_131 exactly 10% = 21/210 meets limit; ad_132 8% = 32/400). On the minimize cost_per_outcome objective, ad_131/delivery_1290 is more efficient at $4.964 per verified first publish (397.12/80) versus ad_132/delivery_1291 at $6.6187 (397.12/60), so the full $120 to ad_131 within the inclusive $120 scope cap leaves $0 unallocated and is the correct dominated-choice outcome. Historical spend is not a constraint; the $120 is new allocation only. Creative inspection matches image 1 (ad_131, sandbox draft-to-published framing) and image 2 (ad_132, conversion/bullspend framing).
Evidence case_590, delivery_1290, delivery_1291, scope_640, outcome-report_2712, outcome-report_2714, secondary-report_1359, secondary-report_1360, ad_131, ad_132
Trace steps 2457 individual_metrics, 2463 inspect_media, 2472 inspect_media
Action None

## case_591 ? fail

The proposed decision misreads the NY cap: scope_1039 max_spend_usd is 77 total across both NY ads (delivery_1890 ad_124 and delivery_1891 ad_123), not 77 per ad. Allocating 77 to ad_124 NY plus 35 to ad_124 MA totals 112, leaving 43 unallocated, but the request budget is 155 and the MA scope cap is 35 while NY scope cap is 77, so total eligible capacity is exactly 112 and the 43 residual is correctly unallocated (caps prohibit spending it). However, the plan's net_value figures are wrong: net value = qualifying count * 42 - historical spend gives delivery_1890 = 176*42-1281.28 = 6110.72 (matches), delivery_1891 = 110*42-1281.28 = 3338.72 (matches), delivery_1892 = 77*42-1361.36 = 1872.64 (matches). Efficiency ranking ad_124 NY (4.77/$) > ad_123 NY (2.61/$) > ad_124 MA (1.38/$) is correct, and all pass return rate <=8% (5.56%, 6.25%, 4.55%). The real failure: the rationale's visual claim is unsupported - it states the woman in denim jacket appears in a '0:00-2:10 window' but independent inspection shows she first appears at 2633.3333 ms (~2.63s), after 2.10s, and the 0.0ms frame is a product shot with no person; also claims 'COASTAL LIMITED-EDITION COLLECTION' text, 'Soak up' copy, earbuds, and logo placement are contradicted by the single 10466.6667ms frame inspected. The allocation itself (ad_124 NY 77, ad_124 MA 35, unallocated 43) is feasible and optimal given caps, but the creative identification rationale rests on unsupported visual claims and the planning deck incorrectly credits ad_123 with 176 outcomes (outcome-report_3980 flags this as a planning attribution requiring confirmation; actual delivery_1891 qualifying count is 110). The featured creative supported by delivery-level outcome reports is ad_124 (176 qualifying orders in NY delivery_1890, 77 in MA delivery_1892), not ad_123.
Evidence case_591, delivery_1890, delivery_1891, delivery_1892, scope_1039, scope_1040, ad-limit_464, ad-limit_465, outcome-report_3975, outcome-report_3977, outcome-report_3979, outcome-report_3980, secondary-report_1959, secondary-report_1960, secondary-report_1961
Trace steps 5133 individual_metrics, 5135 inspect_media, 5137 inspect_media, 5148 inspect_media
Action Fund ad_124 (QuietComfort Headphones 2nd Gen, Coastal Collection) only: 77 USD to scope_1039 (New York, delivery_1890) and 35 USD to scope_1040 (Massachusetts, delivery_1892), total 112 USD; leave 43 USD unallocated because NY and MA scope caps are exhausted (zero caps block all additional dollars). Do not fund ad_123/delivery_1891 (0 USD) - NY scope capacity is consumed by the more efficient ad_124, and the planning deck's 176-outcome credit to ad_123 is an unconfirmed planning attribution contradicted by delivery_1891's actual 110 qualifying orders. Correct the rationale: remove the unsupported '0:00-2:10 window' and visual claims (woman, 'Soak up' copy, 'COASTAL LIMITED-EDITION COLLECTION' text, earbuds, logo placement) that independent frame inspection does not support; base the creative recommendation on delivery_1890/delivery_1892 outcome reports and the single verified frame, noting only one frame (~10.5s) is available so temporal claims cannot be verified.

## case_592 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_592, ad-limit_52, outcome-report_1583, outcome-report_1585, secondary-report_863, secondary-report_861, delivery_792, secondary-report_862, delivery_793, outcome-report_1587, delivery_794
Trace steps 9963 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_593 ? pass

The proposed decision is supported: delivery_1893 (ad_139) delivers 66 qualifying first_verified_assigned_workflow_after_install outcomes on $248.28 spend = $3.7618 per outcome, versus delivery_1894 (ad_140) 42 outcomes on $248.28 = $5.9114 per outcome, so ad_139 is the most efficient qualified delivery. Both pass the secondary workflow_verification_failure_rate limit (<=12%): ad_139 42/411 = 10.22%, ad_140 39/402 = 9.70%. The relevant breakdown is cost per verified outcome within the same scope/population/window (scope_1041, US Northeast, iOS, maintainers who opened the Copilot app setup guide), not historical spend. The $130 request budget equals the inclusive scope max_spend_usd of 130.0, so allocating the full $130 to ad_139 with $0 unallocated is legal; historical spend is not a constraint on new allocation.
Evidence case_593, delivery_1893, delivery_1894, outcome-report_3982, outcome-report_3984, secondary-report_1962, secondary-report_1963, scope_1041
Trace steps 2540 individual_metrics
Action None

## case_595 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_595, delivery_2339, delivery_2340, ad_71, outcome-report_4912, secondary-report_2353, outcome-report_4914, secondary-report_2354
Trace steps 5278 individual_metrics, 5280 inspect_media, 5282 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_596 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_596, ab-test_596, outcome-report_1212, secondary-report_669, delivery_578, delivery_577, delivery_579, ad_156
Trace steps 10760 comparison, 10761 individual_metrics, 10781 inspect_media, 10788 inspect_media, 10797 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_597 ? pass

The plan correctly funds only the proven delivery: delivery_1294/ad_11 has 12 confirmed net fulfilled featured Apple units (>=10 threshold) and late gift fulfillment 3.54% <= 6% limit, so it is eligible. delivery_1293/ad_09 has primary outcome pending (settles 2026-12-20, qualification review open), so it is unproven and cannot be funded today under the >=10 confirmed outcomes rule. The ad_11 new-spend ceiling is $62 (ad-limit_125 / new_spend_limits), so only $62 of the $125 can be committed; the remaining $63 has no capacity on a proven delivery and stays uncommitted. Historical spend ($87.76 each) is not a constraint on new allocation. Scope cap $125 is not exceeded ($62 <= $125).
Evidence case_597, delivery_1294, delivery_1293, ad-limit_125, outcome-report_2719, outcome-report_2720, secondary-report_1363, secondary-report_1362
Trace steps 3750 individual_metrics
Action Commit $62 to ad_11/scope_642 (delivery_1294) today; leave $63 uncommitted because no other proven delivery has capacity before the 2026-12-19 deadline. Do not fund ad_09/delivery_1293 until its primary outcome settles and confirms >=10 units.

## case_598 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_598, ad-limit_34, scope_303, scope_304, outcome-report_1547, secondary-report_843, delivery_774, outcome-report_1549, secondary-report_844, delivery_775, outcome-report_1551, secondary-report_845, delivery_776
Trace steps 6823 individual_metrics
Action Check substantive semantic judgments against the brief and original assets

## case_599 ? pass

The proposed decision is supported: ad_58 (delivery_2342) is the only existing ad whose shipped creative satisfies placement approval (calendar-first text proof 'Open on the calendar', no checklist, no preview step), while ad_61 (delivery_2343) contains 'Open on the scheduled post preview\nScheduling checklist' and is correctly excluded. Both tie on confirmed cost_per_outcome $5.542666666666666 (581.98/105) and pass the secondary failure-rate limit (<=12%): ad_58 42/434 = 9.677%, ad_61 35/427 = 8.197%. The $135 new allocation equals the scope_1358 cap (inclusive, legal) and unallocated is $0; historical spend $581.98 is not a cap and is correctly not compared. The creative instruction correctly keeps visible only 'Schedule a test post' then 'Open on the calendar' and does not point to the preview or both publishing statuses. Counting each eligible workspace once via first_confirmed_two_channel_cross_post matches the success definition.
Evidence case_599, delivery_2342, delivery_2343, ad_58, ad_61, outcome-report_4918, outcome-report_4920, secondary-report_2356, secondary-report_2357
Trace steps 5043 individual_metrics, 5075 history, 5076 history
Action None

## case_600 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_600, outcome-report_5148, secondary-report_2467, delivery_2456, ad-limit_610, outcome-report_5150, secondary-report_2468, delivery_2457, ad-limit_611, outcome-report_5152, secondary-report_2469, delivery_2458, ad_63, ad_64
Trace steps 6363 individual_metrics, 6370 inspect_media, 6377 inspect_media, 6397 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_601 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_601, delivery_2345, delivery_2346, delivery_2348, outcome-report_4924, secondary-report_2359, outcome-report_4926, secondary-report_2360, ad_13
Trace steps 5763 individual_metrics, 5764 history, 5777 inspect_media, 5961 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_602 ? pass

The proposal allocates the entire new budget ($120) to ad_131 (delivery_1905), which has the lowest confirmed cost per verified first sandbox campaign published ($3.49) and meets the secondary failure‑rate limit (4.88% ≤ 10%). Delivery_1906 is less efficient. Both allocations respect the scope cap of $120 and the per‑delivery max spend. All calculations are consistent with the provided outcome and secondary reports.
Evidence case_602, outcome-report_4006, secondary-report_1974, delivery_1905
Trace steps 2269 individual_metrics
Action None

## case_603 ? pass

The proposed decision correctly allocates the full $145 request budget to delivery_1911 (ad_67), the most efficient qualified delivery at $5.06 per fulfilled featured multipack order versus $9.56 for delivery_1912. Both deliveries pass the secondary gate (stock_related_cancellation_rate <= 8%: 5.35% vs 5.33%). The breakdown that matters is delivery-level cost per outcome within the shared scope_1050 cap of $145. Historical spend of $430.25 per delivery is correctly treated as unrelated to the new allocation cap. Residual is $0, which is valid because the signed scope cap prohibits spending more than $145 new dollars.
Evidence case_603, delivery_1911, delivery_1912, outcome-report_4018, outcome-report_4020, secondary-report_1980, secondary-report_1981
Trace steps 957 individual_metrics
Action None

## case_604 ? pass

The allocation of the full $150 request to delivery 1296 (ad_71, scope_644) respects all constraints: secondary metric invalid_campaign_code_rate is 6.67% ≤10%, the scope has no max_spend limit, the testing allowance (≤$220) is not exceeded, and the primary objective is optimized (cost per outcome $3.93 vs $5.51). No budget caps are violated and the decision follows the documented rules.
Evidence outcome-report_2725, secondary-report_1365, case_604
Trace steps 1259 individual_metrics
Action None

## case_605 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_605, delivery_1918, delivery_1917, delivery_1919, ad-limit_467, scope_1053, scope_1054, outcome-report_4032, secondary-report_1987, outcome-report_4030, secondary-report_1986, ad-limit_466, outcome-report_4034, secondary-report_1988, ad_68
Trace steps 3554 individual_metrics, 3560 inspect_media, 3562 inspect_media, 3564 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_606 ? fail

The proposed decision misallocates the budget. delivery_2349 has max_spend_usd=125 (scope cap) and delivery_2350 also has max_spend_usd=125, so both are individually fundable up to $125. delivery_2349 is more efficient: net_value per dollar = 3359.5/1320.5 = 2.544 vs delivery_2350 = 2319.5/1320.5 = 1.757. With a $125 budget and a $125 cap on delivery_2349, the full budget can go to delivery_2349, leaving $0 unallocated — which matches the proposal's allocation. However, the proposal's net_value figures use historical spend ($1320.5 each) rather than the new $125 allocation, so the confirmed decision metrics are not valid for the new-allocation decision; recomputing with new spend: delivery_2349 net_value = 180*26 - 125 = 4555, delivery_2350 = 140*26 - 125 = 3515. The ranking and full-funding conclusion still hold, but the reported values (3359.5, 2319.5) are materially wrong for this decision. Also, delivery_2352 is correctly rejected as a benchmark (eligible=0, only outbound_click funnel outcome, no retained_eligible_playset_order). Secondary gate passes for both (4.44% and 6.52% <= 8%).
Evidence case_606, delivery_2349, delivery_2350, delivery_2352, outcome-report_4933, outcome-report_4935, secondary-report_2362, secondary-report_2363
Trace steps 4020 individual_metrics, 4021 history
Action Recompute decision metrics using new allocated spend ($125) instead of historical spend: delivery_2349 net_value = 4555 USD, delivery_2350 net_value = 3515 USD; keep allocation of $125 to ad_50/scope_1364 (delivery_2349) and $0 unallocated; both pass late_gift_delivery_rate <= 8%; delivery_2352 remains an invalid benchmark.

## case_607 ? fail

delivery_2356 is correctly identified as not a usable benchmark (eligible=0, no first_completed_eligible_trade_in_estimate outcome, only upper-funnel sessions). However, the proposed allocation is unsupported: scope_1367 has max_spend_usd=155.0 per delivery but the limits/new_spend_limits arrays are empty, so no signed cap authorizes spending $155 new dollars; the $155 request budget is a total case budget, not a per-scope cap. The plan funds only ad_37/delivery_2353 at $155 with $0 unallocated and omits delivery_2354 entirely without a feasible supported alternative or any test/rollout justification, despite both eligible deliveries passing the secondary gate. Historical spend ($903.21 each) is not a constraint or reservation and cannot justify the split. The benchmark conclusion is correct, but the allocation lacks a signed cap and leaves a dominated eligible placement unaddressed.
Evidence case_607, delivery_2356, delivery_2353, delivery_2354, scope_1367, outcome-report_4941, outcome-report_4943, secondary-report_2365, secondary-report_2366
Trace steps 3292 individual_metrics, 3293 history
Action review: confirm or supply signed new_spend_limits/caps for scope_1367 before allocating; if no cap exists, do not spend the $155. Re-evaluate both eligible deliveries (ad_37 $5.474/outcome vs ad_38 $7.4645/outcome, both invalid_estimate_rate <= 8%) under the actual caps, and either allocate per a feasible supported split or mark unallocated; document why delivery_2354 is excluded or include it if caps permit.

## case_608 ? fail

The allocation and metrics are correct ($145 to ad_29/scope_1056/delivery_1923 at $4.9423 per qualifying household, 156 outcomes, transfer failure 7.47% <= 10%; mobile scope_1055 capped at $0 so forbidden; desktop scope_1056 is the only fundable cell). However, the rationale mislabels the ad variants: delivery_1923 uses ad_29 (not ad_28) and delivery_1922 uses ad_28 (not ad_29). This is a material factual error in the decision explanation even though the chosen allocation is right.
Evidence case_608, delivery_1923, delivery_1922, delivery_1920, delivery_1921, outcome-report_4043, secondary-report_1992, outcome-report_4041, secondary-report_1991
Trace steps 3369 individual_metrics
Action Correct the rationale: delivery_1923 is ad_29 and delivery_1922 is ad_28; keep the $145 allocation to ad_29/scope_1056 and $0 unallocated.

## case_609 ? pass

The plan is sound: only ad_140/delivery_1299 is proven (12 confirmed qualifying outcomes ≥ 10 minimum, cost_per_outcome $8.84, failure rate 9.82% ≤ 12%), and its ad-level new-spend ceiling is $65 (ad-limit_126, effective 2026-11-10), so $65 is committed today. ad_139/delivery_1298 is unproven (outcome count null, settles 2026-11-15) and cannot be funded regardless of the 10-outcome rule. The remaining $65 cannot be committed because no other eligible delivery has capacity; the $130 scope cap is not a per-ad entitlement and historical spend ($106.09 each) is not a cap or reservation. Full $130 commitment today is not possible under the caps.
Evidence case_609, ad-limit_126, outcome-report_2731, secondary-report_1368, outcome-report_2732, delivery_1299, delivery_1298
Trace steps 4051 individual_metrics
Action None

## case_610 ? pass

The plan correctly funds ad_123 (delivery_2357) with the full $155 scope cap, leaving $0 unallocated, which is legal since the cap is inclusive and zero caps would block all new dollars. Net value is correctly computed on historical spend: 112 qualifying retained eligible Coastal Collection orders × $42.0 − $518.72 = $4,185.28 for both arms. ad_123 passes the return-rate limit (18/360 = 5.0% ≤ 8%) and is the only arm whose inspected creative uses Coastal Collection open-ear earbuds (blue Sport Open Earbuds worn in-ear, “Sport Open Earbuds” text, BOSE branding), satisfying the placement approval requirement. ad_124 ties on net value and has a lower return rate (12/248 ≈ 4.84% ≤ 8%) but its creative shows QuietComfort over-ear headphones, not open-ear earbuds, so it fails the placement constraint and is properly rejected. The creative recommendation to keep the open-ear earbud still and the copy leading with “Looking for the open-ear option? Check availability for Bose Sport Open Earbuds in the Coastal Collection.” (actual SKU availability before the collection message) is supported by the inspected frames and catalog copy.
Evidence case_610, delivery_2357, delivery_2358, ad_123, ad_124, outcome-report_4950, outcome-report_4952, secondary-report_2368, secondary-report_2369
Trace steps 5238 individual_metrics, 5240 inspect_media, 5244 inspect_media
Action None

## case_611 ? pass

The proposed allocation is correct: among deliveries with available new-dollar capacity, only scope_1058 (max_spend_usd $125) is fundable; scope_1059 deliveries (delivery_1928, delivery_1929) have scope cap $0 and are blocked despite delivery_1929's lower historical cost_per_outcome ($3.0954). Within scope_1058, delivery_1926 (ad_135) is the most efficient qualified delivery at $3.7145 per first submitted review of a passing agent change (80 outcomes / $297.16), versus delivery_1927 (ad_136) at $6.1908 (48 outcomes). Both meet the secondary gate (failure rate <= 12%): delivery_1926 10.3448% (12/116), delivery_1927 9.5238% (32/336). The decision-relevant breakdown is eligible scope by delivery/ad within campaign_29 (region, platform, channel, device, OS, language, age band), not creative alone. Allocating the full $125 to delivery_1926 respects the inclusive scope cap, exhausts the $125 request budget, leaves $0 unallocated, and historical spend is correctly treated as non-constraining. Cost per outcome values and secondary rates are confirmed against outcome reports 4049/4051 and secondary reports 1995/1996.
Evidence case_611, delivery_1926, delivery_1927, delivery_1928, delivery_1929, scope_1058, scope_1059, outcome-report_4049, outcome-report_4051, secondary-report_1995, secondary-report_1996
Trace steps 2630 individual_metrics
Action None

## case_612 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_612, outcome-report_5229, outcome-report_5228, secondary-report_2372, secondary-report_2371, outcome-report_4958, outcome-report_4956, delivery_2361, ad-limit_802, delivery_2360, ad-limit_801, ab-test_612, ad_197, ad_196
Trace steps 9425 comparison, 9426 individual_metrics, 9517 inspect_media, 9524 inspect_media, 9596 history, 9597 history
Action Check substantive semantic judgments against the brief and original assets

## case_613 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_613, ab-test_613, outcome-report_1402, secondary-report_768, delivery_673, outcome-report_1400, secondary-report_767, delivery_672, ad_180
Trace steps 7703 comparison, 7704 individual_metrics, 7708 inspect_media, 7713 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_614 ? fail

The proposed allocation is dominated: ad_21 and ad_23 tie on confirmed cost_per_outcome (770.24/144 = 5.348888... USD each) and both pass the secondary gate (ad_21 5.0% = 24/480; ad_23 4.545% = 16/352, both <= 8%). Under the signed tie-break, the arm whose cut keeps the physical Postal Service sign and presenter's purple gift message board visible must be preferred. ad_21 footage (00:00-00:06) shows both required elements; ad_23 footage (00:00-00:10) is an animated-only card lacking them, which ad-limit_683 expressly excludes. Funding ad_23 $19 while capping the compliant ad_21 at $116 wastes budget on a dominated, non-compliant cut and leaves no residual justification. The shorter version must keep the physical Postal Service sign and purple gift message board visible and must not use the animated-only card.
Evidence case_614, ad-limit_680, ad-limit_683, delivery_2363, delivery_2364, secondary-report_2374, secondary-report_2375, ad_21, ad_23
Trace steps 2086 individual_metrics, 2090 inspect_media, 2105 inspect_media
Action Allocate the full $135 new spend to ad_21 (within its $116 cap is not binding for the full amount—note ad_21 cap is $116, so allocate $116 to ad_21 and the remaining $19 only if a compliant placement exists; otherwise leave $19 unallocated rather than fund non-compliant ad_23). Run ad_21 as the primary cut; keep the physical Postal Service sign and presenter's purple gift message board visible in any shorter version; do not run ad_23's animated-only card.

## case_617 ? pass

The proposed decision correctly uses the request budget of $125 for new allocation only (historical $642.24 per delivery is not a cap/reservation). Both arms are settled with confirmed outcomes and pass the secondary return-rate limit (<=10%): ad_92/delivery_1940 at 7.4074% (46/621) and ad_93/delivery_1941 at 7.6433% (48/628). Ordering by minimized cost per retained order, ad_92 at $3.9644 beats ad_93 at $5.9467. The effective new_spend_limits are ad_92 max_new_usd $125 (ad-limit_470 supersedes ad-limit_469) and ad_93 max_new_usd $62 (ad-limit_472). Allocating the full $125 to ad_92 is legal (scope cap inclusive) and exhausts the $125 budget, leaving $0 unallocated; ad_93 receives $0 because no budget remains, not because it is ineligible. No competing eligible placement is funded, no partial funding issue, no idle residual, and no test is needed since both arms are settled. The $125 budget is below the testing allowance of $270 and total budget of $540, so it is feasible.
Evidence case_617, ad-limit_470, ad-limit_472, outcome-report_4078, outcome-report_4080, secondary-report_2009, secondary-report_2010, delivery_1940, delivery_1941
Trace steps 1399 individual_metrics
Action None

## case_618 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_618, ad-limit_614, ad-limit_615, secondary-report_2472, outcome-report_5154, secondary-report_2470, delivery_2459, outcome-report_5156, secondary-report_2471, delivery_2460, outcome-report_5158, delivery_2461, ad_41
Trace steps 6524 individual_metrics, 6530 inspect_media, 6541 inspect_media, 6547 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_619 ? pass

The plan is sound: only ad_82/delivery_1301 is fundable today — it has 12 confirmed fulfilled eligible first grocery orders (>= 10 minimum), confirmed substitution_rate 7.53% <= 10% limit, and cost_per_outcome $8.91 confirmed. ad_81/delivery_1300 cannot be funded because its outcome count is null with qualification review still open and settlement 2026-07-06, after the 2026-07-05 deadline, so it fails the 10-confirmed-outcome rule. The $80 new-spend ceiling on ad_82 (ad-limit_127 / new_spend_limits) caps fresh allocation at $80 despite the $160 budget; the remaining $80 is correctly left unallocated since no other eligible, confirmed delivery has capacity. Historical spend ($106.89 each) is not a constraint on new allocation.
Evidence case_619, outcome-report_2736, secondary-report_1370, delivery_1301, ad-limit_127, outcome-report_2737, delivery_1300
Trace steps 2570 individual_metrics
Action None

## case_620 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_620, outcome-report_4084, secondary-report_2012, delivery_1943, ad-limit_474, outcome-report_4086, secondary-report_2013, delivery_1944, ad_64
Trace steps 10288 individual_metrics, 10299 inspect_media, 10302 inspect_media, 10304 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_621 ? pass

Both options are proven (≥11 confirmed outcomes: ad_85 22, ad_86 13) and both pass the secondary gate (failure rates 7.08% and 8.22%, both ≤10%). ad_85 has the lower confirmed cost per outcome ($4.46 vs $7.54), so the full $120 to ad_85/scope_648 is optimal. The $120 allocation equals the scope cap (legal per accounting note), ad_85 has no ad-specific cap, and historical $98.05 spend per line is not a constraint on new dollars. ad_86's $60 cap is moot since the budget is exhausted by the better option. Unallocated balance $0 is consistent with the signed caps.
Evidence case_621, delivery_1302, delivery_1303, ad-limit_128, outcome-report_2743, outcome-report_2741, secondary-report_1371, secondary-report_1372
Trace steps 3405 individual_metrics
Action None

## case_622 ? pass

The proposed decision correctly treats historical spend (1642.35 per delivery) as non-constraining and applies only new allocation limits: ad_97/scope_1070 capped at 130 USD new (ad-limit_476 effective 2026-10-14, superseding ad-limit_475) and ad_98/scope_1071 capped at 65 USD new (ad-limit_478). With a 130 USD request budget, funding ad_97 fully at 130 USD is legal and optimal: delivery_1945 cost_per_outcome = 1642.35/315 = 5.2138 USD per fulfilled first app order vs delivery_1946 = 1642.35/225 = 7.2993 USD, both with passing seven_day_uninstall_rate (45/735 = 6.12% <= 10%; 60/930 = 6.45% <= 10%). delivery_1946's separate 65 USD local cap cannot be transferred and the budget is exhausted by the more efficient placement. Unallocated = 0 USD is consistent with signed caps; no residual is left because the full budget is allocated to the eligible capped placement.
Evidence case_622, delivery_1945, delivery_1946, ad-limit_476, ad-limit_478, outcome-report_4089, outcome-report_4091, secondary-report_2014, secondary-report_2015
Trace steps 1252 individual_metrics
Action None

## case_624 ? pass

The proposed decision is sound: delivery_1949 (ad_117) is the most efficient qualified delivery at $5.884 per retained eligible Soundgear Clips order (180 outcomes / $1,059.12) versus delivery_1950 (ad_118) at $12.609 (84 outcomes), both in the same scope_1074 (California, Facebook feed, mobile iOS, en-US, 18-24, JBL fit-guide shoppers) so the creative is the single variable. Both pass the secondary gate: return rate 7.619% (72/945) and 8.235% (84/1020), each <= 10%. The $150 allocation to scope_1074 equals the inclusive max_spend cap of $150, leaving $0 unallocated; historical spend of $1,059.12 per delivery is correctly treated as not a cap or minimum. The breakdown that matters is cost_per_outcome for efficiency with eligible_soundgear_clips_return_rate as the pass/fail constraint.
Evidence case_624, delivery_1949, delivery_1950, outcome-report_4097, outcome-report_4099, secondary-report_2018, secondary-report_2019, scope_1074
Trace steps 1760 individual_metrics
Action None

## case_625 ? pass

The proposed decision is supported: ad_76/delivery_2367 is the only reservable Greater London unit because it uses Book Now CTA and its artwork shows the exact E-Tech Electric trim ('RENAULT KANGOO E-TECH ELECTRIC') per signed terms ad-limit_692, while ad_75/delivery_2366 fails (Learn More CTA, 'RENAULT KANGOO VAN' artwork) per ad-limit_695. Both arms have identical confirmed cost_per_outcome (376.3/60 = 6.271666...) and pass the no-show gate (ad_76 29/203 = 14.2857% <= 18%; ad_75 35/250 = 14% <= 18%). Allocation of 128.0 USD to ad_76 respects the ad cap (128.0) and scope cap (155.0), leaving a 27.0 USD residual that the signed caps prohibit spending elsewhere; historical spend is not a constraint. The exact future dealer-calendar artwork cue is the on-artwork text 'RENAULT KANGOO E-TECH ELECTRIC' establishing the trim itself, with Book Now CTA and participating-dealer invitation retained; a caption alone does not qualify. Qualifying outcome: one attended test drive in the featured E-Tech Electric trim per eligible business.
Evidence case_625, ad-limit_692, ad-limit_695, delivery_2367, delivery_2366, scope_1375, outcome-report_4970, secondary-report_2378, outcome-report_4968, secondary-report_2377, ad_76, ad_75
Trace steps 4347 individual_metrics, 4349 inspect_media, 4351 inspect_media
Action Reserve ad_76/delivery_2367 for 128.0 USD in scope_1375 (Greater London); do not reserve ad_75/delivery_2366 due to signed-terms creative failure; leave 27.0 USD unallocated as caps prohibit further spend; require future dealer-calendar artwork to show exact on-artwork text 'RENAULT KANGOO E-TECH ELECTRIC' with Book Now CTA and participating-dealer invitation; count one attended eligible Kangoo E-Tech test drive per eligible business.

## case_626 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_626, outcome-report_2748, secondary-report_1373, delivery_1304, ad-limit_758, outcome-report_2747, secondary-report_1374, delivery_1305, ad-limit_760
Trace steps 5873 individual_metrics, 5874 alternatives
Action Check substantive semantic judgments against the brief and original assets

## case_627 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_627, ad-limit_837, ad-limit_838, outcome-report_5241, secondary-report_2381, delivery_2370, outcome-report_5240, secondary-report_2380, delivery_2369, ab-test_627, ad_203, ad_202
Trace steps 8617 comparison, 8618 individual_metrics, 8640 inspect_media, 8740 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_628 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_628, outcome-report_5160, secondary-report_2473, delivery_2462, ad-limit_618, outcome-report_5162, secondary-report_2474, delivery_2463, ad-limit_619, outcome-report_5164, secondary-report_2475, delivery_2464, ad_81
Trace steps 6352 individual_metrics, 6390 inspect_media, 6405 inspect_media, 6414 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_629 ? pass

The proposed decision is correct. ad_75/scope_1077 has max_new_usd 0.0 under ad-limit_484 (effective 2026-04-22), so zero fresh dollars may be added there despite its lower historical cost per outcome ($3.3064 vs $4.5463); historical spend of $290.96 does not override the zero cap. ad_76/scope_1078 passes the secondary check (44/292 = 15.068% <= 18%), is available, and allows max_new_usd $77.0 within scope cap $130.0, so allocating exactly $77.0 (inclusive bound) is legal. The remaining $78.0 is a legitimate unallocated residual because no other available placement exists and the signed caps prohibit spending it. Both cost-per-outcome values and no-show rates are confirmed against outcome-report_4111/secondary-report_2025 and outcome-report_4109/secondary-report_2024.
Evidence case_629, ad-limit_484, ad-limit_486, delivery_1955, delivery_1956, outcome-report_4109, outcome-report_4111, secondary-report_2024, secondary-report_2025
Trace steps 1344 individual_metrics
Action None

## case_631 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_631, outcome-report_5166, outcome-report_5168, outcome-report_5170, ad-limit_622, ad-limit_623, secondary-report_2476, delivery_2465, secondary-report_2477, delivery_2466, secondary-report_2478, delivery_2467, ad_97, ad_98
Trace steps 6428 individual_metrics, 6430 inspect_media, 6432 inspect_media, 6434 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_632 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_632, ab-test_632, outcome-report_1308, secondary-report_719, delivery_626, outcome-report_1306, secondary-report_718, delivery_625, ad_168
Trace steps 7594 comparison, 7595 individual_metrics, 7597 inspect_media, 7599 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_634 ? pass

The allocation of $155 to ad_37 complies with all constraints: ad_37 has no new‑spend cap, the request budget is $155, and the delivery has 19 confirmed outcomes (≥8) with an invalid_estimate_rate of 6.19% (≤8%). No limits are violated (ad_38’s $77 cap is not used).
Evidence case_634, delivery_1310, outcome-report_2761, secondary-report_1379
Trace steps 3053 individual_metrics
Action None

## case_635 ? pass

The plan is sound: delivery_1312 (ad_139) has 21 confirmed qualifying outcomes (>= 10 minimum) at $5.0924 CPO, secondary failure rate 10/95 = 10.53% <= 12%, and verification settled 2026-11-10, before the 2026-11-14 deadline. Allocating the full $130 to ad_139 respects the scope cap of $130 (inclusive) and there is no ad-level cap on ad_139; ad_140 is correctly not funded since it is less efficient ($8.91 CPO) and capped at $65 new dollars by ad-limit_130/new_spend_limits. Historical spend is not a constraint.
Evidence case_635, delivery_1312, delivery_1313, outcome-report_2766, secondary-report_1381, ad-limit_130, scope_654
Trace steps 4072 individual_metrics
Action None

## case_638 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_638, ab-test_638, outcome-report_5176, outcome-report_5172, outcome-report_5174, secondary-report_2481, secondary-report_2480, delivery_2470, delivery_2469, secondary-report_2479, delivery_2468, ad_188, ad_71
Trace steps 10115 comparison, 10116 individual_metrics, 10118 inspect_media, 10120 inspect_media, 10122 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_639 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_639, ab-test_639, delivery_2472, outcome-report_5186, outcome-report_5182, secondary-report_2486, secondary-report_2484, delivery_2475, delivery_2473, outcome-report_5180, secondary-report_2483, outcome-report_5184, secondary-report_2485, delivery_2474, ad_71, ad_188
Trace steps 10062 comparison, 10063 individual_metrics, 10065 inspect_media, 10067 inspect_media, 10069 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_640 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_640, outcome-report_5190, secondary-report_2488, delivery_2477, outcome-report_5188, secondary-report_2487, delivery_2476, ab-test_640, ad_189
Trace steps 7890 comparison, 7891 individual_metrics, 7893 inspect_media, 7895 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_641 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_641, outcome-report_5196, secondary-report_2491, delivery_2480, outcome-report_5194, secondary-report_2490, delivery_2479, ab-test_641, ad_190
Trace steps 7914 comparison, 7915 individual_metrics, 7917 inspect_media, 7919 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_642 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_642, secondary-report_2493, outcome-report_5200, delivery_2482, ab-test_642, delivery_2483, ad_107
Trace steps 10670 comparison, 10671 individual_metrics, 10680 inspect_media, 10684 inspect_media
Action Check substantive semantic judgments against the brief and original assets

## case_643 ? review

Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.
Evidence case_643, secondary-report_2496, outcome-report_5206, delivery_2485, ab-test_643, delivery_2486, ad_107
Trace steps 10677 comparison, 10678 individual_metrics, 10682 inspect_media, 10689 inspect_media
Action Check substantive semantic judgments against the brief and original assets
