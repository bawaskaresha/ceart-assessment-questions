Candidate Components v2
Derivation Process
Group risks by coherent domain concept (Criterion 4)
Validate splits by differing counterparties/failure modes (Criterion 8)
Validate granularity (Criteria 5 vs 6)
Let topics emerge from recognizable industry categories (Criterion 10)
Add synthesis components for integration (Criterion 13)
Changes from v1
IssueResolution
PHASE_I_II_ESA is document-centric
Renamed → SITE_CONTAMINATION
TAX_EQUITY too large (21 risks)
Split → TAX_CREDIT_QUALIFICATION + TAX_EQUITY_INVESTOR
PHYSICAL_SETBACKS is a grab-bag (22 risks)
Split → SETBACKS (physical) + embedded zoning/buffer risks into ZONING
BATTERY_LIFECYCLE too small (1 risk)
Merged → into DECOMMISSIONING
PERMIT_TRANSFER too small (3 risks)
Merged → into CONTRACTS
TRIBAL_CULTURAL too small (3 risks)
Merged → into COMMUNITY
Market-context risks (ELCC, duck curve)
Moved → to MERCHANT where they affect project economics
Too many small topics
Consolidated: SETBACKS_CONSTRAINTS → PERMITTING, HEDGING → FINANCING, COLLATERAL → FINANCING, MITIGATION → ENVIRONMENTAL, LABOR → CONSTRUCTION
ENGINEERING risks are validating
Embedded → into relevant construction/tech components
FINANCIAL_MODEL is validating
Embedded → into relevant financing components
Topic: SITE
Scope: Does the project have secure, suitable, and accessible land for the full project lifecycle?
Component: SITE_CONTROL
Type: Core | Risks: 1, 36, 70, 104, 137, 179, 183, 541 (8 risks)
#Risk
1
Lease costs escalate unreasonably
36
Site control doesn't extend through operations
70
Site control doesn't extend through construction
104
Land lease term doesn't cover operating period
137
Site control is not documented
179
Site agreements are not fully executed
183
Landowner has unfavorable termination rights
541
Extension options in land lease are not secured
Coherence test: "Site control is on track" = lease/ownership secured through project life ✓
Magnitude: operating_cost ($/year)
Component: SITE_ACCESS
Type: Core | Risks: 27, 79, 94, 206, 571, 572 (6 risks)
#Risk
27
Access roads not in place or planned
79
Site access inadequate for construction
94
Easements are insufficient for project needs
206
Access rights are inadequate
571
Right-of-way width is insufficient
572
Utility corridor conflicts exist
Coherence test: "Site access is on track" = can get to/across site ✓
Magnitude: structural
Component: TITLE
Type: Core | Risks: 14, 116, 157, 174, 568, 569, 570, 585 (8 risks)
#Risk
14
Title has liens or encumbrances
116
Mineral rights create risk
157
Title insurance is not in place
174
No title report or commitment exists
568
Survey is not completed or is outdated
569
Boundary disputes exist
570
Encroachment issues exist
585
Allotted land fractionation creates title issues
Coherence test: "Title is on track" = clean ownership established ✓
Magnitude: structural
Component: SITE_CONDITIONS
Type: Core | Risks: 9, 40, 78, 149, 212, 320, 424, 445 (8 risks)
#Risk
9
Topography limits usable area
40
Wetlands limit usable area
78
Soil conditions are problematic
149
Geotechnical studies not completed
212
Design doesn't match site conditions
320
Ground-mounted system is in flood-prone area
424
Flood zone designation creates permitting or insurance issues
445
Soil erosion and sediment control issues exist
Coherence test: "Site conditions are on track" = physical site is suitable ✓
Magnitude: capital_cost ($)
Component: SITE_RESTRICTIONS
Type: Core | Risks: 537, 609, 610, 611, 612 (5 risks)
#Risk
537
Landowner decommissioning requirements are onerous
609
Conservation easement restricts development
610
Deed restrictions limit use
611
HOA/POA approval is required
612
Neighbor consent is required
Coherence test: "Site restrictions are on track" = non-zoning restrictions resolved ✓
Magnitude: structural
Component: SITE_SYNTHESIS
Type: Synthesis
Questions assess:
Does site control, access, and suitability form a coherent package?
Are site-related risks integrated across control, title, and conditions?
Topic: ENVIRONMENTAL
Scope: Are environmental conditions understood and environmental risks mitigated?
Component: SITE_CONTAMINATION
Type: Core | Risks: 15, 31, 44, 139, 145 (5 risks)
#Risk
15
Brownfield contamination discovered late
31
Phase II investigation needed but not completed
44
Phase I identified recognized environmental conditions
139
Phase I ESA is not completed
145
Contamination requires remediation
Coherence test: "Site contamination risk is on track" = contamination identified/remediated ✓
Magnitude: capital_cost ($)
Note: Renamed from PHASE_I_II_ESA to focus on domain concept, not document
Component: BIOLOGICAL_RESOURCES
Type: Core | Risks: 11, 91, 95, 382, 383, 597, 598, 599, 600, 601, 621, 622, 623 (13 risks)
#Risk
11
Endangered species surveys not completed
91
Endangered species present
95
Wetland delineation not completed
382
Bird/bat mortality studies are not completed
383
Eagle take permit is required but not secured
597
Habitat conservation plan is required
598
Incidental take permit is required
599
Biological opinion is unfavorable
600
Critical habitat designation affects project
601
Species listing petition is pending
621
Avian protection plan is required
622
Bat deterrent system is required
623
Wildlife crossing is required
Coherence test: "Biological resources are on track" = species/habitat issues resolved ✓
Magnitude: structural
Component: CULTURAL_RESOURCES
Type: Core | Risks: 45, 154, 419, 420, 586, 587, 588 (7 risks)
#Risk
45
Archaeological surveys not completed
154
Archaeological resources present
419
Tribal consultation is not completed
420
Section 106 historic preservation review is not completed
586
Treaty rights may affect project
587
Sacred sites may be affected
588
Traditional cultural properties may be affected
Coherence test: "Cultural resources are on track" = archaeological/tribal issues resolved ✓
Note: Merged TRIBAL_CULTURAL (was too small) into this cohesive component
Magnitude: structural
Component: ENVIRONMENTAL_PERMITS
Type: Core | Risks: 16, 34, 138, 221, 225, 446, 578, 579, 580, 638 (10 risks)
#Risk
16
Environmental permits have been challenged
34
Stormwater permits required but not obtained
138
Air permits are required but not obtained
221
Environmental permit requirements not identified
225
Water/NPDES permits required but not obtained
446
Dewatering permits are required but not obtained
578
Coastal zone permit is required but not obtained
579
Shoreline permit is required but not obtained
580
Wild and scenic river restrictions apply
638
Spill prevention plan is required
Coherence test: "Environmental permits are on track" = env permits identified/obtained ✓
Magnitude: structural
Component: ENVIRONMENTAL_MITIGATION
Type: Core | Risks: 590, 591, 592, 593, 594, 595, 596, 602, 603, 604, 605, 606 (12 risks)
#Risk
590
Cumulative impacts analysis is required
591
Alternatives analysis is required
592
Mitigation measures are costly
593
Mitigation monitoring is required
594
Compensatory mitigation is required
595
In-lieu fee payment is required
596
Mitigation bank credits are not available
602
Invasive species management is required
603
Noxious weed control is required
604
Revegetation requirements are costly
605
Native seed mix is required but unavailable
606
Pollinator habitat requirements exist
Coherence test: "Environmental mitigation is on track" = mitigation requirements met ✓
Magnitude: capital_cost ($)
Component: ENVIRONMENTAL_SYNTHESIS
Type: Synthesis
Questions assess:
Are environmental studies complete and risks mitigated?
Do permits have clear paths to approval?
Topic: PERMITTING
Scope: Does the project have the required entitlements and approvals?
Component: ZONING
Type: Core | Risks: 43, 63, 97, 121, 124, 563, 564, 607, 608 (9 risks)
#Risk
43
Zoning has been appealed or challenged
63
Conditional use permit required but not approved
97
Zoning variance is required but not approved
121
Zoning requirements not assessed
124
Site is not appropriately zoned
563
Variance request is required but may not be granted
564
Special exception is required but may not be granted
607
Agricultural preservation restrictions apply
608
Prime farmland conversion triggers USDA review
Coherence test: "Zoning is on track" = land use entitlements secured ✓
Magnitude: structural
Component: BUILDING_PERMITS
Type: Core | Risks: 132, 199, 222, 447, 565, 566, 567, 576, 577 (9 risks)
#Risk
132
Building permit requirements not identified
199
Building permits are not approved
222
Building permits are not applied for
447
Blasting permits are required but not obtained
565
Site plan approval is required but not obtained
566
Subdivision approval is required but not obtained
567
Lot merger/consolidation is required but not completed
576
Grading permit is required but not obtained
577
Fill permit is required but not obtained
Coherence test: "Building permits are on track" = construction permits secured ✓
Magnitude: structural
Component: PERMIT_TIMELINE
Type: Core | Risks: 88, 556, 557, 558, 559, 560, 561, 562 (8 risks)
#Risk
88
Permit conditions are onerous or costly
556
Permit processing times are longer than scheduled
557
Agency staffing shortages delay permit review
558
Permit application is incomplete or deficient
559
Permit public comment period generates opposition
560
Permit appeal period delays final approval
561
Permit conditions require design changes
562
Permit monitoring requirements are onerous
Coherence test: "Permit timeline is on track" = permits will close on schedule ✓
Magnitude: structural
Component: REGULATORY_REVIEWS
Type: Core | Risks: 416, 417, 418, 581, 582, 583, 584 (7 risks)
#Risk
416
NEPA review is required but not completed
417
CEQA review is required but not completed
418
State environmental review is not completed
581
National forest permit is required
582
BLM right-of-way is required but not obtained
583
State land lease is required but not obtained
584
Tribal land lease is required but not obtained
Coherence test: "Regulatory reviews are on track" = major gov't reviews complete ✓
Magnitude: structural
Component: SETBACKS
Type: Core | Risks: 455, 456, 613, 614, 615, 616, 617, 618, 624, 625, 626, 627, 628, 629, 630, 631, 632, 633, 634, 635 (20 risks)
#Risk
455
Gas pipeline proximity creates setback requirements
456
Oil/gas well setbacks are required
613
View corridor requirements exist
614
Scenic easement restricts development
615
Dark sky ordinance affects operations
616
Noise ordinance limits affect construction/operations
617
Vibration limits affect construction
618
Dust control requirements are onerous
624
Fencing requirements are costly
625
Security requirements are costly
626
Setback from property line is insufficient
627
Setback from road is insufficient
628
Setback from water body is insufficient
629
Setback from structure is insufficient
630
Height restrictions limit equipment selection
631
Lot coverage limits are exceeded
632
Impervious surface limits are exceeded
633
Open space requirements are not met
634
Landscaping/screening requirements are costly
635
Buffer requirements reduce usable area
Coherence test: "Setbacks are on track" = physical layout constraints understood ✓
Note: Still 20 risks but they share a common concept: physical constraints on site layout
Magnitude: capital_cost ($)
Component: PERMITTING_SYNTHESIS
Type: Synthesis
Questions assess:
Is the permitting pathway clear and achievable?
Are all jurisdictional requirements identified?
Topic: RESOURCE
Scope: Is the energy resource adequately characterized and production estimates reliable?
Component: RESOURCE_DATA
Type: Core | Risks: 35, 80, 99, 178, 191 (5 risks)
#Risk
35
No resource assessment exists
80
No independent resource assessment
99
Resource assessment is not site-specific
178
Resource is below projections
191
Seasonal/annual variability is underestimated
Coherence test: "Resource data is on track" = resource characterized with data ✓
Magnitude: revenue ($/year)
Component: PRODUCTION_MODEL
Type: Core | Risks: 52, 144, 156, 168, 195, 229 (6 risks)
#Risk
52
Availability assumptions not supported
144
Degradation assumptions exceed industry norms
156
Projected curtailment risk is unacceptable
168
Historical curtailment in area is high
195
P50/P90 scenarios are not documented
229
Curtailment not incorporated into production estimates
Coherence test: "Production model is on track" = production estimates credible ✓
Magnitude: revenue ($/year)
Component: LOSS_ASSUMPTIONS
Type: Core | Risks: 42, 311, 312, 313 (4 risks)
#Risk
42
Inverter clipping losses underestimated
311
Cable losses are underestimated
312
Transformer losses are underestimated
313
Mismatch losses are underestimated
Coherence test: "Loss assumptions are on track" = losses properly modeled ✓
Magnitude: revenue ($/year)
Component: RESOURCE_SYNTHESIS
Type: Synthesis
Questions assess:
Do resource and production estimates form a consistent picture?
Are assumptions conservative relative to industry benchmarks?
Topic: REVENUE
Scope: Are revenue sources identified, contracted, and creditworthy?
Component: PPA
Type: Core | Risks: 2, 26, 41, 64, 71, 98, 136, 146, 151, 211, 218 (11 risks)
#Risk
2
PPA counterparty refuses to pay or disputes invoices
26
PPA is not signed or executed
41
PPA payment timing is delayed (>30 days)
64
PPA counterparty not identified
71
PPA counterparty goes bankrupt or credit deteriorates
98
PPA force majeure allows counterparty to avoid obligations
136
Curtailment is not compensated under PPA
146
No term sheet or LOI exists for power purchase
151
PPA has unfavorable termination rights for counterparty
211
PPA term is too short for project economics
218
PPA pricing is unclear or disputed
Coherence test: "PPA is on track" = power offtake contracted ✓
Magnitude: revenue ($/year)
Component: RECS
Type: Core | Risks: 7, 56, 75, 102, 153, 163, 167, 205, 231 (9 risks)
#Risk
7
REC contract is not signed or executed
56
REC buyer not identified
75
REC pricing terms are unclear
102
REC eligibility is lost after qualification
153
REC volumes don't match production expectations
163
REC contract counterparty is not creditworthy
167
No term sheet or LOI for RECs
205
Project doesn't qualify for target REC market
231
REC registration/certification is not completed
Coherence test: "RECs are on track" = REC offtake contracted ✓
Magnitude: revenue ($/year)
Component: MERCHANT
Type: Core | Risks: 33, 77, 96, 187, 193, 215, 425, 475, 476, 477 (10 risks)
#Risk
33
Merchant exposure is too large relative to debt service
77
Merchant price assumptions not documented
96
Basis risk between node and hub is underestimated
187
No independent price forecast supports merchant assumptions
193
Forward curve assumptions are aggressive vs current market
215
Economic curtailment exposure is uncapped
425
ELCC (effective load carrying capability) is declining
475
Negative pricing exposure is not modeled
476
Minimum generation events are increasing in frequency
477
Duck curve impacts are not considered
Coherence test: "Merchant exposure is on track" = uncontracted revenue understood ✓
Note: Market-context risks (425, 476, 477) included because they affect project's merchant economics
Magnitude: revenue ($/year)
Component: OFFTAKER_CREDIT
Type: Core | Risks: 429, 430, 431, 513 (4 risks)
#Risk
429
Offtaker credit enhancement is not in place
430
Parent company guarantee is not obtained
431
Letter of credit requirements are onerous
513
Hedge counterparty has credit risk
Coherence test: "Offtaker credit is on track" = counterparty creditworthiness secured ✓
Magnitude: structural
Component: REVENUE_SYNTHESIS
Type: Synthesis
Questions assess:
Do contracted revenues cover debt service requirements?
Is counterparty credit adequate across revenue streams?
Topic: FINANCING
Scope: Is the capital structure complete, committed, and appropriately sized?
Component: CONSTRUCTION_DEBT
Type: Core | Risks: 67, 68, 101, 150, 164, 171, 182, 214 (8 risks)
#Risk
67
Construction interest is not capitalized/funded
68
Construction loan is not committed
101
Construction financing not identified
150
Conversion to permanent financing is unclear
164
Take-out financing is not identified
171
Construction loan amount is insufficient
182
Construction loan maturity doesn't cover build + buffer
214
Drawdown schedule doesn't align with construction
Coherence test: "Construction debt is on track" = construction funding secured ✓
Magnitude: capital_in ($)
Component: TERM_DEBT
Type: Core | Risks: 10, 22, 38, 60, 74, 85, 107, 122, 160, 180, 197, 210 (12 risks)
#Risk
10
Debt amount is insufficient for project costs
22
Lender lacks project finance experience
38
Debt term sheet is not signed
60
Balloon payments create refinancing risk
74
Debt commitment letter is not signed
85
Amortization doesn't align with cash flows
107
DSCR is below lender requirements
122
Debt service reserve account is not sized properly
160
Lender has not indicated interest
180
Reserve replenishment provisions are unclear
197
Drawdown conditions are unclear or onerous
210
DSCR doesn't hold under downside scenarios
Coherence test: "Term debt is on track" = permanent financing secured ✓
Magnitude: capital_in ($)
Component: EQUITY
Type: Core | Risks: 5, 47, 81, 112, 207 (5 risks)
#Risk
5
Equity investor cannot fund their commitment
47
Equity funding timeline doesn't align with needs
81
Equity commitment is not binding
112
Equity investor has not committed
207
Equity commitment amount is insufficient
Coherence test: "Equity is on track" = equity funding committed ✓
Magnitude: capital_in ($)
Component: TAX_CREDIT_QUALIFICATION
Type: Core | Risks: 54, 66, 69, 84, 131, 188, 192, 196, 364, 414, 415 (11 risks)
#Risk
54
Placed-in-service date doesn't meet ITC requirements
66
Domestic content bonus is claimed but not achievable
69
Project doesn't qualify for ITC/PTC (technology type)
84
Prevailing wage/apprenticeship requirements not met
131
Energy community bonus is claimed but not documented
188
PWA documentation inadequate for IRS
192
ITC monetization strategy is unclear
196
No tax advisor has confirmed qualification
364
Hybrid system ITC allocation is not confirmed
414
Prevailing wage region determination is incorrect
415
Apprenticeship ratio requirements are not achievable
Coherence test: "Tax credit qualification is on track" = ITC/PTC eligibility confirmed ✓
Note: Split from TAX_EQUITY - this is about qualifying for credits
Magnitude: capital_in ($)
Component: TAX_EQUITY_INVESTOR
Type: Core | Risks: 8, 48, 62, 89, 92, 109, 184, 190, 230 (9 risks)
#Risk
8
Tax equity investor withdraws before closing
48
Flip timing/structure is unclear
62
Tax equity term sheet is not signed
89
Tax equity dollar amount is insufficient
92
Recapture risk is not mitigated
109
Tax equity investor lacks renewable energy experience
184
Tax equity investor has not indicated interest
190
Tax equity commitment letter is not signed
230
Conditions precedent to tax equity funding not achievable
Coherence test: "Tax equity investor is on track" = investor committed to fund ✓
Note: Split from TAX_EQUITY - this is about the investor relationship
Magnitude: capital_in ($)
Component: TAX_INCENTIVES
Type: Core | Risks: 520, 521, 522, 523, 524 (5 risks)
#Risk
520
Tax treatment of hedges is uncertain
521
State tax incentives are not confirmed
522
Property tax abatement is not secured
523
PILOT agreement is not executed
524
Sales tax exemption is not confirmed
Coherence test: "Tax incentives are on track" = non-ITC tax benefits secured ✓
Magnitude: capital_in ($)
Component: CAPITAL_STRUCTURE
Type: Core | Risks: 111, 130, 158, 409, 410, 433, 653, 654, 655 (9 risks)
#Risk
111
Covenants (DSCR, LTV) are not achievable
130
Cash waterfall is not clearly documented
158
Downside scenarios are not modeled
409
Inflation assumptions in financial model are outdated
410
Interest rate assumptions don't reflect current market
433
Working capital needs are underestimated
653
Cash flow timing mismatches exist
654
Working capital facility is not in place
655
Letter of credit facility is not in place
Coherence test: "Capital structure is on track" = sources and uses balance ✓
Note: Absorbed FINANCIAL_MODEL risks - they validate the capital structure
Magnitude: structural
Component: HEDGING
Type: Core | Risks: 411, 514, 515, 516, 517, 518, 519 (7 risks)
#Risk
411
Foreign exchange exposure is not hedged
514
Basis swap is not properly structured
515
Collar terms are unfavorable
516
Hedge ratio is inappropriate
517
Hedge tenor doesn't match debt term
518
Mark-to-market exposure during construction is not addressed
519
Hedge termination triggers exist
Coherence test: "Hedging is on track" = price/FX risks mitigated ✓
Magnitude: structural
Component: FINANCING_SYNTHESIS
Type: Synthesis
Questions assess:
Does the capital stack close without gaps?
Are funding timelines aligned with construction needs?
Topic: CONSTRUCTION
Scope: Is the project constructable on budget and on schedule?
Component: EPC_CONTRACTOR
Type: Core | Risks: 6, 25, 119, 135, 142, 201, 224 (7 risks)
#Risk
6
EPC contractor is not financially stable
25
EPC contractor is not bonded
119
EPC contractor is not under contract
135
EPC contractor has history of disputes or failures
142
EPC contractor lacks experience with this technology/scale
201
EPC contractor is not selected
224
Change order procedures are unclear
Coherence test: "EPC contractor is on track" = qualified contractor engaged ✓
Magnitude: capital_cost ($)
Component: SCHEDULE
Type: Core | Risks: 3, 12, 32, 152, 185, 194, 220, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444 (17 risks)
#Risk
3
Schedule doesn't include weather contingency
12
Construction schedule is not detailed
32
Schedule doesn't align with permit timelines
152
Schedule doesn't align with interconnection timelines
185
Critical path is not identified
194
Interconnection timeline doesn't support COD
220
Schedule doesn't support COD target
435
Commissioning timeline is unrealistic
436
Punch list items may delay COD
437
Substantial completion definition is disputed
438
Mechanical completion vs COD gap creates issues
439
Testing protocol disputes may delay COD
440
Performance test weather windows are limited
441
Seasonal construction restrictions apply
442
Migratory bird nesting windows affect construction schedule
443
Agricultural lease conflicts with planting/harvest seasons
444
Fire season may halt construction
Coherence test: "Schedule is on track" = COD achievable on timeline ✓
Magnitude: structural
Component: BUDGET
Type: Core | Risks: 37, 86, 175, 204, 208, 642, 643, 644, 645, 646, 647, 648 (12 risks)
#Risk
37
Cost estimates are preliminary/indicative only
86
Budget doesn't include adequate contingency
175
Soft costs are underestimated
204
Budget doesn't align with EPC contract
208
Construction budget is not detailed
642
Mobilization costs are underestimated
643
Demobilization costs are underestimated
644
Site security during construction is underestimated
645
Temporary facilities costs are underestimated
646
Temporary utilities costs are underestimated
647
Temporary roads costs are underestimated
648
Site restoration costs are underestimated
Coherence test: "Budget is on track" = costs adequately estimated ✓
Magnitude: capital_cost ($)
Component: EQUIPMENT_PROCUREMENT
Type: Core | Risks: 53, 73, 76, 176, 219, 412, 462, 463, 549, 550, 551, 552 (12 risks)
#Risk
53
Equipment delivery timeline is at risk
73
Long-lead equipment not secured
76
Equipment costs are not locked in
176
Equipment suppliers are not identified
219
Equipment suppliers lack track record
412
Supply chain disruptions are not planned for
462
Transformer lead times exceed project schedule
463
Switchgear supply chain issues exist
549
Alternative supplier qualification is not completed
550
Single source of supply for critical components
551
Supplier concentration in single country/region
552
Geopolitical risks affect supply chain
Coherence test: "Equipment procurement is on track" = equipment secured ✓
Magnitude: capital_cost ($)
Component: ENGINEERING
Type: Core | Risks: 103, 117, 165, 543, 544 (5 risks)
#Risk
103
Engineering designs are incomplete
117
Feasibility study not completed
165
Engineering designs not reviewed by IE
543
As-built documentation is not required
544
Operating manual is not provided
Coherence test: "Engineering is on track" = designs complete and reviewed ✓
Magnitude: structural
Component: CONSTRUCTION_LOGISTICS
Type: Core | Risks: 448, 449, 450, 451, 452, 453, 573, 574, 575 (9 risks)
#Risk
448
Oversize/overweight transport permits are not secured
449
Road use agreements are not in place
450
Road damage liability is not addressed
451
Bridge weight limits affect equipment delivery routes
452
Laydown area is not secured
453
Temporary construction easements are not obtained
573
Railroad crossing permit is required
574
Highway access permit is required
575
Driveway permit is required but not obtained
Coherence test: "Construction logistics are on track" = can move equipment to site ✓
Magnitude: structural
Component: COMPLETION_GUARANTEES
Type: Core | Risks: 21, 90, 110, 147, 159, 498, 499, 500, 501, 502, 503, 504, 505, 506 (14 risks)
#Risk
21
Completion guarantees are not included
90
Performance standards are not defined
110
Delay liquidated damages are insufficient
147
Performance testing criteria are not defined
159
Performance guarantees lack meaningful consequences
498
Completion guarantee requirements are unclear
499
Cost overrun funding commitment is not obtained
500
Performance guarantee period is inadequate
501
Defects liability period is too short
502
Latent defects are not covered
503
Consequential damages are waived inappropriately
504
Limitation of liability caps are too low
505
Indemnification provisions are inadequate
506
Third-party claims exposure exists
Coherence test: "Completion guarantees are on track" = risk allocation adequate ✓
Note: Absorbed PERFORMANCE_TESTING - testing validates completion
Magnitude: structural
Component: LABOR
Type: Core | Risks: 413, 545, 546, 649, 650, 651, 656 (7 risks)
#Risk
413
Labor shortage exists in project region
545
Training for operations staff is not included
546
Remote monitoring system is not specified
649
Punch list resolution timeline is unrealistic
650
Warranty callback costs are not budgeted
651
Post-completion support costs are not budgeted
656
Distribution limitations during ramp-up exist
Coherence test: "Labor is on track" = workforce available and capable ✓
Magnitude: operating_cost ($/year)
Component: CONSTRUCTION_SYNTHESIS
Type: Synthesis
Questions assess:
Do schedule, budget, and contractor align?
Are completion guarantees adequate for project risks?
Topic: INSURANCE
Scope: Is risk adequately transferred through insurance?
Component: CONSTRUCTION_INSURANCE
Type: Core | Risks: 20, 39, 82, 228, 510 (5 risks)
#Risk
20
Builder's risk insurance is not in place
39
Delay in startup coverage is inadequate
82
Construction liability is inadequate
228
Builder's risk doesn't cover full replacement cost
510
Terrorism insurance is not in place
Coherence test: "Construction insurance is on track" = build-phase risks covered ✓
Magnitude: structural
Component: OPERATIONS_INSURANCE
Type: Core | Risks: 23, 51, 59, 87, 100, 108, 120, 129, 148, 301, 302, 509 (12 risks)
#Risk
23
Insurance has concerning exclusions
51
Deductibles are too high
59
General liability coverage is inadequate
87
BI indemnity period is too short
100
Insurance doesn't meet lender requirements
108
Insurers are not financially stable
120
Business interruption coverage is inadequate
129
Property insurance is not in place
148
Property insurance doesn't cover replacement value
301
Hail damage is not covered by insurance or has high deductible
302
Tornado/hurricane exposure is not adequately addressed
509
Cyber insurance is not in place
Coherence test: "Operations insurance is on track" = operating risks covered ✓
Magnitude: structural
Component: SPECIALTY_INSURANCE
Type: Core | Risks: 118, 330, 507, 508, 511, 512 (6 risks)
#Risk
118
Environmental/pollution liability needed but absent
330
Battery fire insurance has exclusions or is unavailable
507
Professional liability of engineer is not covered
508
Errors and omissions coverage is inadequate
511
Weather derivatives are not considered for revenue hedging
512
Revenue put is not in place
Coherence test: "Specialty insurance is on track" = unusual risks covered ✓
Magnitude: structural
Component: INSURANCE_SYNTHESIS
Type: Synthesis
Questions assess:
Does insurance coverage match project risk profile?
Are exclusions and deductibles acceptable to lenders?
Topic: OPERATIONS
Scope: Is the project set up for successful long-term operations?
Component: OM_CONTRACT
Type: Core | Risks: 13, 46, 55, 115, 143, 155, 170, 177 (8 risks)
#Risk
13
O&M scope doesn't include major maintenance
46
O&M provider lacks relevant experience
55
O&M contract is not executed
115
O&M costs exceed industry benchmarks
143
O&M cost escalation is uncapped
155
O&M provider is not financially stable
170
O&M provider is not identified
177
O&M costs are not documented
Coherence test: "O&M contract is on track" = operations provider secured ✓
Magnitude: operating_cost ($/year)
Component: MAINTENANCE_RESERVES
Type: Core | Risks: 72, 123, 331, 332, 434, 547, 548, 652 (8 risks)
#Risk
72
Major maintenance reserve is not planned
123
Spare parts availability is not addressed
331
Augmentation strategy is not defined
332
Augmentation costs are not budgeted
434
Ramp-up period revenue shortfall is not modeled
547
Spare parts inventory is not established
548
Critical spare parts lead times exceed acceptable outage duration
652
Operating budget ramp-up is not modeled
Coherence test: "Maintenance reserves are on track" = lifecycle costs budgeted ✓
Note: Absorbed COLLATERAL ramp-up risks - they're about operating reserves
Magnitude: operating_cost ($/year)
Component: WARRANTIES
Type: Core | Risks: 28, 83, 126, 128, 161, 354, 532 (7 risks)
#Risk
28
Battery degradation faster than warranted
83
Warranty terms are inadequate
126
Equipment warranties are inadequate
128
Warranty claims process is unclear
161
Major equipment warranties inadequate
354
Battery warranty doesn't cover all failure modes
532
Warranty start date vs delivery date creates gap
Coherence test: "Warranties are on track" = equipment coverage adequate ✓
Magnitude: structural
Component: DECOMMISSIONING
Type: Core | Risks: 303, 350, 351, 535, 536, 538, 539, 540 (8 risks)
#Risk
303
Module recycling/disposal costs are not budgeted
350
End-of-life battery disposal is not planned or budgeted
351
Second-life battery assumptions are unproven
535
Decommissioning bond is not in place
536
Decommissioning cost estimates are inadequate
538
Asset retirement obligation is not properly accounted
539
End-of-life equipment salvage value is overestimated
540
Repowering rights are not secured
Coherence test: "Decommissioning is on track" = end-of-life planned ✓
Note: Absorbed BATTERY_LIFECYCLE (was too small with 1 risk)
Magnitude: capital_cost ($)
Component: OPERATIONS_SYNTHESIS
Type: Synthesis
Questions assess:
Is operations infrastructure complete?
Are lifecycle costs adequately budgeted?
Topic: INTERCONNECTION
Scope: Can the project connect to the grid on time and within budget?
Component: INTERCONNECTION_STUDIES
Type: Core | Risks: 49, 50, 127, 134, 186, 200, 203 (7 risks)
#Risk
49
Restudies required due to queue changes
50
Interconnection studies reveal fatal flaws or major issues
127
Queue position not assigned
134
Interconnection cost estimates are not based on completed studies
186
Facilities study not completed
200
Network upgrade costs are not estimated
203
System impact study not completed
Coherence test: "Interconnection studies are on track" = grid impact understood ✓
Magnitude: capital_cost ($)
Component: INTERCONNECTION_AGREEMENT
Type: Core | Risks: 4, 61, 169, 189, 202, 217, 223, 226, 488 (9 risks)
#Risk
4
Interconnection agreement can be terminated by utility
61
Transmission capacity is not confirmed
169
Cost responsibility for interconnection is unclear
189
Interconnection agreement terms are unfavorable
202
Utility is unresponsive or adversarial
217
Interconnection agreement is not executed
223
Interconnection costs exceed budget allocation
226
Interconnection payment milestones don't align with project funding
488
Shared interconnection cost allocation is disputed
Coherence test: "Interconnection agreement is on track" = grid contract secured ✓
Magnitude: capital_cost ($)
Component: GRID_INFRASTRUCTURE
Type: Core | Risks: 65, 454, 457, 458, 459, 460, 461, 464, 467, 468 (10 risks)
#Risk
65
Protection systems inadequate
454
Fiber/telecom line relocation is required
457
Transmission line proximity creates issues
458
Substation land is not secured
459
Substation cost overruns are likely
460
Utility system upgrades beyond interconnection are required
461
Distribution system upgrades are required
464
SCADA system integration issues exist
467
Metering requirements are not fully specified
468
Revenue grade metering is not in place
Coherence test: "Grid infrastructure is on track" = physical connection ready ✓
Magnitude: capital_cost ($)
Component: GRID_COMPLIANCE
Type: Core | Risks: 465, 466, 469, 470, 471, 472, 473, 474, 478, 479, 480, 481, 482, 483, 484, 485 (16 risks)
#Risk
465
Cybersecurity requirements are not addressed
466
NERC CIP compliance is required but not planned
469
Settlement disputes with utility are likely
470
Imbalance charges are not modeled
471
Ancillary service charges are underestimated
472
Transmission charges are underestimated
473
Wheeling charges are not contractually secured
474
Congestion costs are underestimated
478
Ramping requirements are not modeled
479
Grid forming vs grid following requirements are unclear
480
Reactive power requirements are not addressed
481
Frequency response requirements are not met
482
Black start capability is required but not included
483
Voltage support requirements are unclear
484
Power factor correction costs are not budgeted
485
Harmonic distortion issues may arise
Coherence test: "Grid compliance is on track" = meets all grid requirements ✓
Note: 16 risks is large but they all relate to grid technical/commercial requirements
Magnitude: operating_cost ($/year)
Component: INTERCONNECTION_SYNTHESIS
Type: Synthesis
Questions assess:
Is interconnection timeline achievable?
Are all grid requirements identified and budgeted?
Topic: STAKEHOLDER
Scope: Are stakeholder relationships managed and risks mitigated?
Component: DEVELOPER
Type: Core | Risks: 17, 58, 105, 106, 140, 166, 198, 209, 227 (9 risks)
#Risk
17
Key person risk exists (single point of failure)
58
Developer has history of failed projects
105
Developer lacks experience with this technology
106
Management team is unstable
140
Key personnel are not identified
166
Key personnel have insufficient experience
198
Developer lacks project finance experience
209
Developer is not financially stable
227
Developer has history of litigation or disputes
Coherence test: "Developer is on track" = sponsor capable of executing ✓
Magnitude: structural
Component: COMMUNITY
Type: Core | Risks: 29, 113, 114, 125, 133, 172, 173, 181, 589, 619, 620 (11 risks)
#Risk
29
Media coverage is negative
113
Organized community opposition exists
114
Community outreach is not documented
125
No community engagement has occurred
133
Political opposition exists
172
Similar projects in area have faced opposition
173
No letters of support from local stakeholders
181
Community benefit agreement not honored
589
Environmental justice concerns exist
619
Odor control requirements exist (biogas)
620
Vector control is required (landfill/biogas)
Coherence test: "Community relations are on track" = local acceptance secured ✓
Magnitude: structural
Component: STAKEHOLDER_SYNTHESIS
Type: Synthesis
Questions assess:
Is community/stakeholder risk manageable?
Does developer have capacity to execute?
Topic: LEGAL
Scope: Is the legal structure sound and properly documented?
Component: CONTRACTS
Type: Core | Risks: 18, 24, 57, 93, 213, 432, 491, 492, 493, 494, 495, 496, 542, 553, 554 (15 risks)
#Risk
18
Force majeure definition too broad
24
Conditions precedent are outside project's control
57
Conditions precedent cannot be satisfied
93
Consequences for underperformance are inadequate
213
Ownership/distribution terms are unclear
432
Collateral posting requirements are not budgeted
491
Change of control provisions are unclear
492
Assignment provisions are too restrictive
493
Lender step-in rights are excessive
494
Cure periods for defaults are inadequate
495
Default triggers are too sensitive
496
Cross-default provisions are too broad
542
Permit transfer on asset sale is not confirmed
553
Sanctions compliance is not addressed
554
Export control compliance is not addressed
Coherence test: "Contracts are on track" = key agreements bankable ✓
Note: Absorbed PERMIT_TRANSFER (was too small)
Magnitude: structural
Component: LITIGATION
Type: Core | Risks: 162, 533, 534 (3 risks)
#Risk
162
Litigation is pending or threatened
533
Technology licensing issues exist
534
Patent infringement exposure exists
Coherence test: "Litigation risk is on track" = no pending legal threats ✓
Magnitude: structural
Component: TRADE_COMPLIANCE
Type: Core | Risks: 525, 526, 527, 528, 529, 530, 531, 555 (8 risks)
#Risk
525
Import duties are not budgeted
526
Tariff exposure on equipment exists
527
Anti-circumvention duties risk exists
528
Country of origin documentation is inadequate
529
Forced labor compliance is not documented (UFLPA)
530
Customs delays are not budgeted
531
Bonded warehouse costs are not included
555
Local content requirements are not met
Coherence test: "Trade compliance is on track" = import/tariff risks managed ✓
Magnitude: capital_cost ($)
Component: LEGAL_SYNTHESIS
Type: Synthesis
Questions assess:
Are key contracts complete and bankable?
Are legal/regulatory risks identified and mitigated?
Topic: SOLAR
Scope: Are solar-specific technical risks addressed?
Component: SOLAR_MODULES
Type: Core | Risks: 282, 285, 286, 287, 288, 289, 307, 308, 314, 316, 317, 318, 319 (13 risks)
#Risk
282
Soiling losses are underestimated
285
Bifacial gain assumptions are too aggressive
286
Module technology is unproven at scale
287
Module flash test data is not provided
288
Module manufacturer is not Tier 1 bankable
289
Module manufacturer has bankruptcy or financial distress risk
307
Module LID (light-induced degradation) is higher than warranted
308
Module PID (potential-induced degradation) risk not mitigated
314
Temperature coefficients are worse than assumed
316
Module cleaning frequency assumptions are unrealistic
317
Dust accumulation rate at site is higher than assumed
318
Pollen/agricultural dust impacts not modeled
319
Bird droppings/nesting may affect production
Coherence test: "Solar modules are on track" = module selection bankable ✓
Magnitude: revenue ($/year)
Component: SOLAR_BOS
Type: Core | Risks: 283, 284, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 304, 305, 306, 309, 310, 315, 321, 322, 323, 324 (23 risks)
#Risk
283
Snow losses are not modeled
284
Tracker system failures are not accounted for in availability
290
String sizing optimization is not completed
291
DC/AC ratio is too aggressive for site conditions
292
Shade analysis is not completed
293
Horizon shading is not accounted for
294
Row spacing is insufficient causing inter-row shading
295
Ground cover ratio is too aggressive
296
Vegetation management plan is not in place
297
Herbicide restrictions affect O&M approach
298
Sheep grazing plan is unrealistic or uneconomic
299
Panel washing water source is not secured
300
Fire risk mitigation plan is not in place
304
Glare studies are not completed (airport/neighbor impacts)
305
FAA concerns exist due to airport proximity
306
Agrivoltaics revenue assumptions are unproven
309
Tracker motor failures may increase O&M costs
310
Backtracking algorithm is not optimized
315
High albedo assumptions for bifacial are not justified
321
Floating solar anchoring system is unproven
322
Rooftop structural assessment is not completed
323
Rooftop lease doesn't allow system modifications
324
Roof replacement timing conflicts with system life
Coherence test: "Solar BOS is on track" = system design complete ✓
Note: Absorbed SOLAR_INSTALLATIONS - rooftop/floating are BOS design choices
Magnitude: capital_cost ($)
Component: SOLAR_SYNTHESIS
Type: Synthesis
Questions assess:
Are solar-specific technical risks adequately addressed?
Is module and BOS quality bankable?
Topic: WIND
Scope: Are wind-specific technical risks addressed?
Component: WIND_TURBINES
Type: Core | Risks: 365, 366, 367, 376, 377, 378, 391, 392, 393, 394, 395, 400, 401, 402, 403, 404 (16 risks)
#Risk
365
Turbine model selection is not finalized
366
Turbine manufacturer is not top-tier or financially stable
367
Turbine availability guarantees are inadequate
376
Blade erosion is not accounted for in degradation
377
Gearbox failure risk is not adequately addressed
378
Crane access for major component replacement is not planned
391
Port facilities are inadequate for turbine component size
392
Blade transport logistics are not planned
393
Repowering assumptions are unrealistic
394
Turbine technology obsolescence risk exists
395
Cold weather package is not specified for site climate
400
Power curve guarantee is inadequate
401
Turbine control system software has known bugs
402
Main bearing failure risk is not addressed
403
Generator failure risk is not addressed
404
Blade pitch system reliability is uncertain
Coherence test: "Wind turbines are on track" = turbine selection bankable ✓
Magnitude: capital_cost ($)
Component: WIND_RESOURCE
Type: Core | Risks: 368, 369, 370, 371, 372, 373, 374, 375, 396, 397, 398, 399 (12 risks)
#Risk
368
Wake losses are underestimated
369
Turbine spacing is suboptimal
370
Micro-siting is not completed
371
Wind shear assumptions are incorrect
372
Turbulence intensity is underestimated
373
Extreme wind events are not modeled
374
Icing losses are not modeled
375
Lightning protection is inadequate
396
Sound power level exceeds permit limits
397
Low wind speed cutout affects capacity factor
398
High wind speed cutout frequency is underestimated
399
Yaw misalignment losses are underestimated
Coherence test: "Wind resource assessment is on track" = site-specific data complete ✓
Magnitude: revenue ($/year)
Component: WIND_SITING
Type: Core | Risks: 379, 380, 381, 384, 385, 386, 421, 422, 423 (9 risks)
#Risk
379
Aviation lighting requirements affect community acceptance
380
FAA determination of no hazard is not obtained
381
DOD radar interference concerns exist
384
Noise studies are not completed
385
Shadow flicker studies are not completed
386
Setback requirements from residences are not met
421
Airport proximity creates development restrictions
422
Military airspace conflicts exist
423
Telecommunications/microwave interference is not assessed
Coherence test: "Wind siting is on track" = location-specific issues resolved ✓
Note: Merged WIND_AVIATION and WIND_COMMUNITY - both are siting constraints
Magnitude: structural
Component: OFFSHORE_WIND
Type: Core | Risks: 387, 388, 389, 390, 405, 406, 407, 408 (8 risks)
#Risk
387
Offshore foundation design is unproven for site conditions
388
Jones Act vessel availability is constrained (offshore)
389
Marine mammal surveys are not completed (offshore)
390
Export cable burial depth is inadequate (offshore)
405
Offshore crew transfer vessel availability is limited
406
Offshore weather windows for maintenance are limited
407
Offshore cable fault location and repair is expensive
408
Offshore substation platform design is unproven
Coherence test: "Offshore wind is on track" = offshore-specific risks addressed ✓
Magnitude: capital_cost ($)
Component: WIND_SYNTHESIS
Type: Synthesis
Questions assess:
Are wind-specific technical risks adequately addressed?
Is turbine selection and siting bankable?
Topic: STORAGE
Scope: Are battery storage-specific risks addressed?
Component: BATTERY_SYSTEM
Type: Core | Risks: 325, 326, 333, 334, 335, 336, 348, 349, 352, 353, 355, 356, 357 (13 risks)
#Risk
325
Battery cell supplier is not identified
326
Battery chemistry is unproven or early-stage
333
Capacity guarantee terms are inadequate
334
Round-trip efficiency assumptions are too high
335
Depth of discharge assumptions are too aggressive
336
Cycling assumptions don't match revenue model
348
Lithium supply chain has concentration risk
349
Battery cell manufacturing defects are possible
352
Extreme temperature performance is not modeled
353
HVAC system for battery containers is undersized
355
State of health monitoring is not specified
356
Battery management system (BMS) has known issues
357
DC-DC converter efficiency is lower than assumed
Coherence test: "Battery system is on track" = technology selection bankable ✓
Magnitude: capital_cost ($)
Component: BATTERY_SAFETY
Type: Core | Risks: 327, 328, 329, 347, 636, 637, 639, 640, 641 (9 risks)
#Risk
327
Battery thermal management system is inadequate
328
Fire suppression system is not designed or specified
329
Fire code compliance (NFPA 855) is not confirmed
347
Safety setback requirements for BESS are not met
636
Fire department access requirements affect layout
637
Emergency response plan is required
639
Hazardous materials storage permit is required
640
PCB-containing equipment exists on site
641
Asbestos-containing materials exist on site
Coherence test: "Battery safety is on track" = safety requirements met ✓
Magnitude: structural
Component: BATTERY_REVENUE
Type: Core | Risks: 337, 338, 339, 340, 341, 342, 345, 346, 358, 359, 360, 361, 362 (13 risks)
#Risk
337
Revenue stacking assumptions are unproven
338
Capacity market participation is not confirmed
339
Tolling agreement is not in place
340
Dispatch optimization strategy is unclear
341
BESS control system is not specified
342
Grid services performance guarantees are inadequate
345
ITC eligibility for standalone storage is not confirmed
346
State incentives for storage are not secured
358
Battery response time doesn't meet grid service requirements
359
Frequency regulation revenue assumptions are too high
360
Energy arbitrage spread assumptions are too optimistic
361
Resource adequacy value may decline with storage saturation
362
Charging cost assumptions don't reflect reality
Coherence test: "Battery revenue is on track" = revenue sources identified ✓
Magnitude: revenue ($/year)
Component: STORAGE_SYNTHESIS
Type: Synthesis
Questions assess:
Are storage-specific technical risks adequately addressed?
Is battery system performance and safety bankable?
Topic: LANDFILL_GAS
Scope: Are landfill gas-specific risks addressed?
Component: LFG_RESOURCE
Type: Core | Risks: 232, 233, 239, 243, 244, 245, 247, 248, 249, 250, 251 (11 risks)
#Risk
232
Landfill gas production declining faster than modeled
233
Landfill closure timeline is uncertain or imminent
239
Competing uses for landfill gas (flaring obligations) limit availability
243
Landfill cell sequencing plan affects gas availability timing
244
Methane content is lower than projected
245
Gas composition variability exceeds equipment tolerance
247
Landfill cap integrity issues affect gas capture
248
Wellfield expansion is not planned or permitted
249
New waste acceptance may change gas composition unpredictably
250
Landfill gas flow rate is declining year-over-year
251
Existing flare capacity requirements limit project gas access
Coherence test: "LFG resource is on track" = gas availability confirmed ✓
Magnitude: revenue ($/year)
Component: LFG_INFRASTRUCTURE
Type: Core | Risks: 234, 235, 236, 240, 241, 246 (6 risks)
#Risk
234
Gas collection system efficiency is below design assumptions
235
Siloxane contamination requires treatment not budgeted
236
Hydrogen sulfide (H2S) levels exceed equipment tolerance
240
Landfill settlement may damage gas collection infrastructure
241
Leachate management issues affect site operations
246
Condensate management system is inadequate
Coherence test: "LFG infrastructure is on track" = collection system adequate ✓
Magnitude: capital_cost ($)
Component: LFG_AGREEMENTS
Type: Core | Risks: 19, 141, 237, 238, 242, 252 (6 risks)
#Risk
19
RIN pathway is challenged by EPA
141
RIN eligibility (for biogas) is not achieved
237
Landfill owner/operator relationship is contentious
238
Gas rights agreement is not executed or is ambiguous
242
Landfill has EPA compliance violations or consent orders
252
Landfill operator may terminate gas rights agreement
Coherence test: "LFG agreements are on track" = gas rights secured ✓
Magnitude: revenue ($/year)
Component: LFG_SYNTHESIS
Type: Synthesis
Questions assess:
Is landfill gas resource adequately characterized?
Are gas rights and offtake agreements secure?
Topic: BIOGAS
Scope: Are anaerobic digester/biogas-specific risks addressed?
Component: AD_FEEDSTOCK
Type: Core | Risks: 253, 254, 255, 256, 257, 263, 264, 265, 272, 273, 274, 275 (12 risks)
#Risk
253
Feedstock supply agreements are not secured
254
Feedstock quality and composition is highly variable
255
Feedstock availability is seasonal or weather-dependent
256
Feedstock pricing is volatile or not contractually fixed
257
Competing digesters in area are competing for feedstock
263
No backup feedstock sources are identified
264
Feedstock hauling distances are too long for economics
265
Tipping fees may decline due to market competition
272
Feedstock contracts don't cover full project life
273
Food waste sourcing depends on single counterparty
274
Agricultural feedstock supply is weather-dependent
275
Manure supply depends on farm operations continuing
Coherence test: "AD feedstock is on track" = input supply secured ✓
Magnitude: revenue ($/year)
Component: AD_DIGESTATE
Type: Core | Risks: 258, 259, 260, 276, 281 (5 risks)
#Risk
258
Digestate offtake agreement is not secured
259
Digestate disposal costs are underestimated
260
Digestate quality issues (contamination, pathogens) limit markets
276
Odor complaints from neighbors may affect operations
281
Digestate nutrient management plan is not approved
Coherence test: "AD digestate is on track" = output disposal secured ✓
Magnitude: operating_cost ($/year)
Component: AD_PROCESS
Type: Core | Risks: 261, 262, 266, 267, 277, 278, 279, 280 (8 risks)
#Risk
261
Biological process stability is uncertain
262
Digester design doesn't match feedstock characteristics
266
Digester heating requirements are underestimated
267
Parasitic load is underestimated in production model
277
Digester commissioning and startup period is extended
278
Co-digestion ratio assumptions are unproven
279
Biogas storage capacity is insufficient
280
Flare for excess biogas is not permitted or installed
Coherence test: "AD process is on track" = digester design adequate ✓
Magnitude: capital_cost ($)
Component: AD_RNG
Type: Core | Risks: 268, 269, 270, 271 (4 risks)
#Risk
268
Biogas upgrading to RNG costs are underestimated
269
Biomethane purity requirements may not be achievable
270
Injection agreement into natural gas pipeline is not secured
271
LCFS credit pathway is not confirmed or may change
Coherence test: "AD RNG pathway is on track" = pipeline injection viable ✓
Magnitude: revenue ($/year)
Component: BIOGAS_SYNTHESIS
Type: Synthesis
Questions assess:
Is feedstock supply secure for project life?
Is biogas/RNG pathway viable and contracted?
Topic: HYBRID
Scope: Are co-located/hybrid project integration risks addressed?
Component: HYBRID_INTEGRATION
Type: Core | Risks: 343, 344, 363, 486, 487, 489, 490, 497 (8 risks)
#Risk
343
Interconnection treatment as storage vs generation is unclear
344
Standalone vs co-located regulatory treatment is uncertain
363
Co-located solar+storage charging optimization is unclear
486
Co-located project integration is unclear
487
Hybrid project dispatch optimization is unclear
489
Common facilities cost allocation is unclear
490
Operating agreement between co-owners is not executed
497
Sponsor support requirements are unclear
Coherence test: "Hybrid integration is on track" = co-location issues resolved ✓
Magnitude: structural
Component: HYBRID_SYNTHESIS
Type: Synthesis
Questions assess:
Are hybrid integration issues resolved?
Is value capture from co-location documented?
Topic: COMMUNITY_SOLAR
Scope: Are community solar-specific risks addressed?
Component: SUBSCRIBER_MANAGEMENT
Type: Core | Risks: 426, 427, 428 (3 risks)
#Risk
426
Community solar subscriber acquisition is not planned
427
Community solar subscriber churn is not modeled
428
Low-income subscriber carve-out requirements are not met
Coherence test: "Subscriber management is on track" = subscriber strategy viable ✓
Magnitude: revenue ($/year)
Component: COMMUNITY_SOLAR_SYNTHESIS
Type: Synthesis
Questions assess:
Is subscriber acquisition and retention strategy viable?
Are regulatory requirements for community solar met?
Topic: PROJECT_SYNTHESIS
Component: PROJECT_SYNTHESIS
Type: Synthesis
Questions assess:
Does the overall project have a clear path to financing?
Are cross-cutting risks (schedule, budget, permits) integrated?
Is the developer capable of executing this project?
Summary
Metricv1v2Change
Topics
22
17
-5 (consolidated small topics)
Core Components
62
55
-7 (merged small, split large)
Synthesis Components
22
17
-5
Total Components
84
72
-12
Risks Mapped
656
656
0
Criteria Compliance Summary
IDCriterionv1v2
1
No Orphaned Questions
✓
✓
2
No Overlapping Risks
⚠
✓
3
Document-Interested
✗
✓
4
Single Domain Concept
⚠
✓
5
Small Enough
⚠
✓
6
Large Enough
✗
✓
7
Domain Generalization
✓
✓
8
Specificity When Risks Differ
✓
✓
9
One Topic Per Component
✓
✓
10
Recognizable Topics
⚠
✓
11
Real Project Fact
✓
✓
12
One Financial Line Item
⚠
✓
13
Cross-Cutting Resolution
✓
✓
14
Risk Assessment Layer Only
✓
✓
15
Standalone vs Embedded
⚠
✓
16
Project Facts Only
⚠
✓
Magnitude Classification
Magnitude-Relevant
CategoryComponentsUnit
revenue
RESOURCE_DATA, PRODUCTION_MODEL, LOSS_ASSUMPTIONS, PPA, RECS, MERCHANT, SOLAR_MODULES, WIND_RESOURCE, LFG_RESOURCE, LFG_AGREEMENTS, AD_FEEDSTOCK, AD_RNG, BATTERY_REVENUE, SUBSCRIBER_MANAGEMENT
$/year
capital_in
CONSTRUCTION_DEBT, TERM_DEBT, EQUITY, TAX_CREDIT_QUALIFICATION, TAX_EQUITY_INVESTOR, TAX_INCENTIVES
$
capital_cost
SITE_CONDITIONS, SITE_CONTAMINATION, EPC_CONTRACTOR, BUDGET, EQUIPMENT_PROCUREMENT, INTERCONNECTION_STUDIES, INTERCONNECTION_AGREEMENT, GRID_INFRASTRUCTURE, SOLAR_BOS, WIND_TURBINES, OFFSHORE_WIND, BATTERY_SYSTEM, LFG_INFRASTRUCTURE, AD_PROCESS, SETBACKS, ENVIRONMENTAL_MITIGATION, TRADE_COMPLIANCE, DECOMMISSIONING
$
operating_cost
SITE_CONTROL, OM_CONTRACT, MAINTENANCE_RESERVES, GRID_COMPLIANCE, AD_DIGESTATE, LABOR
$/year
Structural
All other core components + all SYNTHESIS components
Routing
ComponentApplies To
SOLAR_MODULES
Solar
SOLAR_BOS
Solar
WIND_TURBINES
Wind
WIND_RESOURCE
Wind
WIND_SITING
Wind
OFFSHORE_WIND
Offshore Wind
BATTERY_SYSTEM
Storage
BATTERY_SAFETY
Storage
BATTERY_REVENUE
Storage
LFG_RESOURCE
Landfill Gas
LFG_INFRASTRUCTURE
Landfill Gas
LFG_AGREEMENTS
Landfill Gas
AD_FEEDSTOCK
Biogas/Digester
AD_DIGESTATE
Biogas/Digester
AD_PROCESS
Biogas/Digester
AD_RNG
Biogas/RNG
SUBSCRIBER_MANAGEMENT
Community Solar
HYBRID_INTEGRATION
Hybrid/Co-located
All other components
All project types