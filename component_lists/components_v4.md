# Component Taxonomy v4 (Ground-Up)

## Methodology

Built from first principles using only the risk inventory and component criteria.

**Approach**:
1. Identify "real project facts" that persist through the lifecycle (#11)
2. Group by coherent domain concept (#4) using test: "If X is on track, does that imply progress on all sub-concerns?"
3. Split when counterparties, failure modes, or evidence sources differ materially (#8)
4. Validate granularity: PM would track as one workstream or two? (#6)
5. Let topics emerge from recognizable industry categories (#10)

---

## Topic: SITE

**What this covers**: Do we have secure rights to suitable land?

### Component: LAND_RIGHTS
**Type**: Core

**Addresses**: The agreement with the landowner—lease or purchase, term, renewal options, termination rights, and decommissioning obligations.

**Representative risks**: Site control doesn't extend through operations; landowner has unfavorable termination rights; extension options not secured; decommissioning requirements onerous.

**Counterparty**: Landowner

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Land rights are on track" = we have a secure agreement with the landowner through project life. ✓

---

### Component: SITE_ACCESS
**Type**: Core

**Addresses**: Physical and legal ability to access the site—roads, easements, rights-of-way, and utility corridors.

**Representative risks**: Access roads not in place; easements insufficient; right-of-way width insufficient; utility corridor conflicts.

**Counterparty**: Various (neighbors, utilities, government)

**Magnitude**: structural

**Coherence test**: "Site access is on track" = we can get to and across the site. ✓

---

### Component: TITLE
**Type**: Core

**Addresses**: Legal chain of ownership—liens, encumbrances, mineral rights, surveys, boundaries, and title insurance.

**Representative risks**: Title has liens; mineral rights create risk; boundary disputes exist; no title report exists.

**Evidence source**: Title company, public records

**Magnitude**: structural

**Coherence test**: "Title is on track" = we have clear ownership with no surprises. ✓

---

### Component: SITE_SUITABILITY
**Type**: Core

**Addresses**: Physical characteristics of the land—topography, soils, geotechnical conditions, wetlands, and flood risk.

**Representative risks**: Topography limits usable area; soil conditions problematic; geotechnical studies not completed; flood zone creates issues.

**Evidence source**: Engineering studies, surveys

**Magnitude**: capital_cost ($)

**Coherence test**: "Site suitability is on track" = the land is physically appropriate for the project. ✓

---

### Component: SITE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across site components—do land rights, access, title, and suitability form a coherent package?

---

## Topic: ENVIRONMENTAL

**What this covers**: Are environmental conditions understood and managed?

### Component: CONTAMINATION
**Type**: Core

**Addresses**: Presence of contamination—Phase I/II ESA findings, brownfield conditions, remediation requirements.

**Representative risks**: Phase I identified RECs; Phase II investigation needed; contamination requires remediation; brownfield discovered late.

**Evidence source**: Phase I/II ESA reports

**Magnitude**: capital_cost ($)

**Coherence test**: "Contamination risk is on track" = we know what's in the ground and how to deal with it. ✓

---

### Component: PROTECTED_RESOURCES
**Type**: Core

**Addresses**: Biological and cultural resources requiring protection—endangered species, wetlands, archaeological sites, tribal concerns.

**Representative risks**: Endangered species present; wetland delineation not completed; archaeological surveys not completed; tribal consultation not completed.

**Evidence source**: Biological surveys, cultural studies, tribal consultation

**Magnitude**: structural

**Coherence test**: "Protected resources are on track" = we know what's there and have a path to compliance. ✓

---

### Component: ENVIRONMENTAL_MITIGATION
**Type**: Core

**Addresses**: Required mitigation measures—compensatory mitigation, monitoring, revegetation, habitat conservation.

**Representative risks**: Mitigation measures costly; compensatory mitigation required; mitigation bank credits unavailable; revegetation requirements costly.

**Evidence source**: Agency consultation, permit conditions

**Magnitude**: capital_cost ($)

**Coherence test**: "Environmental mitigation is on track" = we know what's required and it's budgeted. ✓

---

### Component: ENVIRONMENTAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across environmental components—are studies complete and mitigation achievable?

---

## Topic: PERMITTING

**What this covers**: Do we have the required government approvals?

### Component: LAND_USE_ENTITLEMENTS
**Type**: Core

**Addresses**: Zoning and land use approvals—zoning compliance, variances, conditional use permits, site plan approval.

**Representative risks**: Site not appropriately zoned; variance required but not approved; conditional use permit required; zoning appealed.

**Counterparty**: Local planning authority

**Magnitude**: structural

**Coherence test**: "Land use entitlements are on track" = we have (or will get) permission to use this land for a power project. ✓

---

### Component: CONSTRUCTION_PERMITS
**Type**: Core

**Addresses**: Permits to build—building permits, grading permits, construction-phase environmental permits.

**Representative risks**: Building permits not approved; grading permit required; stormwater permit not obtained; air permit required.

**Counterparty**: Local building department, environmental agencies

**Magnitude**: structural

**Coherence test**: "Construction permits are on track" = we can start building when ready. ✓

---

### Component: MAJOR_REVIEWS
**Type**: Core

**Addresses**: Significant government reviews—NEPA, CEQA, state environmental review, federal land permits.

**Representative risks**: NEPA review required but not completed; CEQA review required; BLM right-of-way required; tribal land lease required.

**Counterparty**: Federal/state agencies

**Magnitude**: structural

**Coherence test**: "Major reviews are on track" = big-picture government approval pathway is clear. ✓

---

### Component: PERMIT_RISK
**Type**: Core

**Addresses**: Process risks affecting permits—timeline, conditions, appeals, public opposition during permitting.

**Representative risks**: Permit processing times longer than scheduled; permit conditions require design changes; permit appeal delays approval; public comment generates opposition.

**Magnitude**: structural

**Coherence test**: "Permit risk is on track" = permits will close on schedule without deal-breaking conditions. ✓

---

### Component: PERMITTING_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across permitting—is the full entitlement pathway clear and achievable?

---

## Topic: RESOURCE

**What this covers**: Do we know what the project will produce?

### Component: RESOURCE_ASSESSMENT
**Type**: Core

**Addresses**: Characterization of the energy resource—data quality, site-specificity, independence, and variability.

**Representative risks**: No resource assessment exists; assessment not site-specific; no independent assessment; seasonal variability underestimated.

**Evidence source**: Resource reports, third-party assessments

**Magnitude**: revenue ($/year)

**Coherence test**: "Resource assessment is on track" = we have credible data on the energy available at this site. ✓

---

### Component: PRODUCTION_ESTIMATE
**Type**: Core

**Addresses**: Translation of resource to output—availability, degradation, curtailment, losses, and P50/P90 scenarios.

**Representative risks**: Availability assumptions not supported; degradation exceeds norms; curtailment not incorporated; P50/P90 not documented.

**Evidence source**: Production model, independent engineer review

**Magnitude**: revenue ($/year)

**Coherence test**: "Production estimate is on track" = we have a credible forecast of energy output. ✓

---

### Component: RESOURCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across resource—do data and estimates form a consistent, conservative picture?

---

## Topic: OFFTAKE

**What this covers**: Who will buy what the project produces?

### Component: POWER_PURCHASE
**Type**: Core

**Addresses**: The PPA—counterparty identification, negotiation, execution, and key terms (price, term, curtailment, termination).

**Representative risks**: PPA counterparty not identified; no term sheet exists; PPA not signed; curtailment not compensated; unfavorable termination rights.

**Counterparty**: Power offtaker (utility, corporate, etc.)

**Magnitude**: revenue ($/year)

**Coherence test**: "Power purchase is on track" = we have (or are progressing toward) a contract to sell power. ✓

---

### Component: REC_SALES
**Type**: Core

**Addresses**: REC contracts—buyer identification, eligibility, pricing, volumes, and registration.

**Representative risks**: REC buyer not identified; no term sheet; REC contract not signed; project doesn't qualify; REC eligibility lost.

**Counterparty**: REC buyer

**Magnitude**: revenue ($/year)

**Coherence test**: "REC sales are on track" = we have (or are progressing toward) a contract to sell RECs. ✓

---

### Component: MERCHANT_EXPOSURE
**Type**: Core

**Addresses**: Uncontracted revenue—merchant share, price assumptions, basis risk, and market dynamics.

**Representative risks**: Merchant exposure too large; no independent price forecast; basis risk underestimated; negative pricing not modeled.

**Magnitude**: revenue ($/year)

**Coherence test**: "Merchant exposure is on track" = uncontracted revenue is understood and acceptable. ✓

---

### Component: OFFTAKER_CREDIT
**Type**: Core

**Addresses**: Creditworthiness of revenue counterparties—offtaker credit, guarantees, collateral, credit enhancement.

**Representative risks**: Offtaker credit enhancement not in place; parent guarantee not obtained; counterparty credit deteriorates.

**Magnitude**: structural

**Coherence test**: "Offtaker credit is on track" = we'll actually get paid. ✓

---

### Component: OFFTAKE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across offtake—do contracted revenues plus acceptable merchant cover debt service?

---

## Topic: CAPITAL

**What this covers**: Where does the money come from?

### Component: CONSTRUCTION_FINANCING
**Type**: Core

**Addresses**: Funding during construction—construction loan commitment, amount, maturity, draws, and conversion.

**Representative risks**: Construction loan not committed; amount insufficient; maturity doesn't cover build; conversion to permanent unclear.

**Counterparty**: Construction lender

**Magnitude**: capital_in ($)

**Coherence test**: "Construction financing is on track" = we can fund the build. ✓

---

### Component: TERM_DEBT
**Type**: Core

**Addresses**: Permanent debt—lender relationship, commitment, amount, amortization, covenants, and reserves.

**Representative risks**: Lender has not indicated interest; term sheet not signed; DSCR below requirements; reserves not sized.

**Counterparty**: Term lender

**Magnitude**: capital_in ($)

**Coherence test**: "Term debt is on track" = we have (or are progressing toward) committed permanent financing. ✓

---

### Component: SPONSOR_EQUITY
**Type**: Core

**Addresses**: Equity contribution—investor commitment, amount, funding timeline, and binding nature.

**Representative risks**: Equity investor has not committed; commitment not binding; amount insufficient; timeline doesn't align.

**Counterparty**: Equity investor

**Magnitude**: capital_in ($)

**Coherence test**: "Sponsor equity is on track" = equity will fund when needed. ✓

---

### Component: TAX_CREDITS
**Type**: Core

**Addresses**: ITC/PTC qualification—technology eligibility, prevailing wage, domestic content, energy community, and timing.

**Representative risks**: Project doesn't qualify for ITC/PTC; prevailing wage not met; domestic content not achievable; placed-in-service timing at risk.

**Evidence source**: Tax advisor opinion

**Magnitude**: capital_in ($)

**Coherence test**: "Tax credits are on track" = we'll get the credits we're expecting. ✓

---

### Component: TAX_EQUITY
**Type**: Core

**Addresses**: Tax equity partnership—investor relationship, commitment, structure, and conditions precedent.

**Representative risks**: Tax equity investor has not indicated interest; term sheet not signed; commitment not signed; flip structure unclear.

**Counterparty**: Tax equity investor

**Magnitude**: capital_in ($)

**Coherence test**: "Tax equity is on track" = we have (or are progressing toward) a tax equity partner. ✓

---

### Component: CAPITAL_STACK
**Type**: Core

**Addresses**: Overall sources and uses—sufficiency, timing alignment, working capital, and downside resilience.

**Representative risks**: Cash waterfall not documented; downside scenarios not modeled; working capital underestimated; sources don't cover uses.

**Magnitude**: structural

**Coherence test**: "Capital stack is on track" = the money adds up and timing works. ✓

---

### Component: CAPITAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across capital—does the full capital structure close without gaps?

---

## Topic: CONSTRUCTION

**What this covers**: Can we build it on time and on budget?

### Component: EPC_CONTRACTOR
**Type**: Core

**Addresses**: The builder—selection, contract, financial stability, experience, bonding, and change procedures.

**Representative risks**: EPC contractor not selected; contractor not under contract; contractor not financially stable; contractor lacks experience.

**Counterparty**: EPC contractor

**Magnitude**: capital_cost ($)

**Coherence test**: "EPC contractor is on track" = we have a capable, contracted builder. ✓

---

### Component: CONSTRUCTION_BUDGET
**Type**: Core

**Addresses**: Cost estimates—completeness, contingency, alignment with contract, and soft costs.

**Representative risks**: Cost estimates preliminary; budget lacks contingency; budget doesn't align with EPC contract; soft costs underestimated.

**Magnitude**: capital_cost ($)

**Coherence test**: "Construction budget is on track" = costs are well-understood and adequately funded. ✓

---

### Component: CONSTRUCTION_SCHEDULE
**Type**: Core

**Addresses**: Timeline—detail, critical path, milestones, weather contingency, and alignment with permits/interconnection.

**Representative risks**: Schedule not detailed; critical path not identified; doesn't align with interconnection; COD target not achievable.

**Magnitude**: structural

**Coherence test**: "Construction schedule is on track" = we can hit COD. ✓

---

### Component: EQUIPMENT
**Type**: Core

**Addresses**: Major equipment procurement—supplier identification, delivery timeline, cost lock-in, and supply chain.

**Representative risks**: Equipment suppliers not identified; long-lead equipment not secured; costs not locked; supply chain disruption risk.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Equipment is on track" = we can get what we need when we need it. ✓

---

### Component: COMPLETION_RISK
**Type**: Core

**Addresses**: Risk allocation for completion—guarantees, performance standards, LDs, defect liability, and testing.

**Representative risks**: Completion guarantees not included; performance standards not defined; delay LDs insufficient; defect liability too short.

**Magnitude**: structural

**Coherence test**: "Completion risk is on track" = if something goes wrong, we're protected. ✓

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across construction—do contractor, budget, schedule, and equipment align?

---

## Topic: INTERCONNECTION

**What this covers**: Can we connect to the grid?

### Component: GRID_STUDIES
**Type**: Core

**Addresses**: Interconnection study process—queue position, system impact study, facilities study, and findings.

**Representative risks**: Queue position not assigned; system impact study not completed; facilities study not completed; studies reveal issues.

**Counterparty**: Utility/ISO

**Magnitude**: capital_cost ($)

**Coherence test**: "Grid studies are on track" = we know what grid connection requires. ✓

---

### Component: INTERCONNECTION_AGREEMENT
**Type**: Core

**Addresses**: The interconnection contract—execution, cost responsibility, terms, and timeline alignment.

**Representative risks**: Interconnection agreement not executed; cost responsibility unclear; terms unfavorable; timeline doesn't support COD.

**Counterparty**: Utility

**Magnitude**: capital_cost ($)

**Coherence test**: "Interconnection agreement is on track" = we have (or are progressing toward) a grid contract. ✓

---

### Component: GRID_INFRASTRUCTURE
**Type**: Core

**Addresses**: Physical connection—substation, protection systems, metering, upgrades, and compliance.

**Representative risks**: Substation land not secured; protection systems inadequate; metering not specified; NERC compliance not planned.

**Magnitude**: capital_cost ($)

**Coherence test**: "Grid infrastructure is on track" = we can physically connect and meet grid requirements. ✓

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across interconnection—is the full grid pathway achievable on time and budget?

---

## Topic: OPERATIONS

**What this covers**: Is the project set up for long-term success?

### Component: OM_PROVIDER
**Type**: Core

**Addresses**: The operator—identification, contract, experience, financial stability, scope, and costs.

**Representative risks**: O&M provider not identified; contract not executed; provider lacks experience; costs exceed benchmarks.

**Counterparty**: O&M provider

**Magnitude**: operating_cost ($/year)

**Coherence test**: "O&M provider is on track" = we have a capable, contracted operator. ✓

---

### Component: LIFECYCLE_COSTS
**Type**: Core

**Addresses**: Long-term cost planning—major maintenance reserves, spare parts, augmentation, and operating budget.

**Representative risks**: Major maintenance reserve not planned; spare parts not addressed; augmentation costs not budgeted; operating budget ramp-up not modeled.

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Lifecycle costs are on track" = we've budgeted for the full operating life. ✓

---

### Component: WARRANTIES
**Type**: Core

**Addresses**: Equipment warranty coverage—terms, claims process, coverage adequacy, and timing.

**Representative risks**: Warranty terms inadequate; claims process unclear; major equipment warranties inadequate; warranty start date creates gap.

**Counterparty**: Equipment suppliers

**Magnitude**: structural

**Coherence test**: "Warranties are on track" = if equipment fails, we're covered. ✓

---

### Component: DECOMMISSIONING
**Type**: Core

**Addresses**: End-of-life planning—cost estimates, bonding, asset retirement obligations, salvage, and repowering.

**Representative risks**: Decommissioning bond not in place; cost estimates inadequate; salvage value overestimated; repowering rights not secured.

**Magnitude**: capital_cost ($)

**Coherence test**: "Decommissioning is on track" = we have a plan and funding for end-of-life. ✓

---

### Component: OPERATIONS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across operations—is the project set up for successful long-term operations?

---

## Topic: INSURANCE

**What this covers**: Is risk adequately transferred?

### Component: CONSTRUCTION_INSURANCE
**Type**: Core

**Addresses**: Insurance during build—builder's risk, delay in startup, construction liability.

**Representative risks**: Builder's risk not in place; DSU coverage inadequate; builder's risk doesn't cover replacement cost; liability inadequate.

**Counterparty**: Insurers

**Magnitude**: structural

**Coherence test**: "Construction insurance is on track" = build-phase risks are covered. ✓

---

### Component: OPERATIONS_INSURANCE
**Type**: Core

**Addresses**: Insurance during operations—property, business interruption, liability, and specialty coverage.

**Representative risks**: Property insurance not in place; BI coverage inadequate; deductibles too high; doesn't meet lender requirements.

**Counterparty**: Insurers

**Magnitude**: structural

**Coherence test**: "Operations insurance is on track" = operating risks are covered. ✓

---

### Component: INSURANCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across insurance—does coverage match project risk profile?

---

## Topic: SPONSOR

**What this covers**: Who's behind this and are stakeholders aligned?

### Component: DEVELOPER_CAPABILITY
**Type**: Core

**Addresses**: Sponsor qualifications—experience, track record, financial stability, key personnel, and capacity.

**Representative risks**: Developer lacks experience with technology; history of failed projects; management unstable; key person risk exists.

**Magnitude**: structural

**Coherence test**: "Developer capability is on track" = the sponsor can execute this project. ✓

---

### Component: COMMUNITY_RELATIONS
**Type**: Core

**Addresses**: Local stakeholder relationships—engagement, opposition, political support, and benefit agreements.

**Representative risks**: No community engagement occurred; organized opposition exists; political opposition exists; similar projects faced opposition.

**Magnitude**: structural

**Coherence test**: "Community relations are on track" = local stakeholders are manageable. ✓

---

### Component: SPONSOR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across sponsor—is the team capable and are stakeholders aligned?

---

## Topic: LEGAL

**What this covers**: Is the legal structure sound?

### Component: CONTRACT_TERMS
**Type**: Core

**Addresses**: Key contract provisions—conditions precedent, force majeure, defaults, assignments, and liability.

**Representative risks**: Conditions precedent outside control; force majeure too broad; default triggers too sensitive; assignment too restrictive.

**Magnitude**: structural

**Coherence test**: "Contract terms are on track" = key agreements are bankable. ✓

---

### Component: LEGAL_RISKS
**Type**: Core

**Addresses**: Legal exposure—pending litigation, IP issues, trade compliance, and sanctions.

**Representative risks**: Litigation pending; patent infringement exposure; forced labor compliance not documented; sanctions not addressed.

**Magnitude**: structural

**Coherence test**: "Legal risks are on track" = no legal threats to the project. ✓

---

### Component: LEGAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across legal—are contracts complete and legal risks mitigated?

---

## Topic: SOLAR

**What this covers**: Solar-specific technology risks

### Component: SOLAR_EQUIPMENT
**Type**: Core

**Addresses**: Solar technology selection—modules, inverters, trackers, manufacturer quality, and performance characteristics.

**Representative risks**: Module manufacturer not Tier 1; technology unproven at scale; bifacial assumptions aggressive; tracker reliability uncertain.

**Counterparty**: Module/inverter/tracker suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Solar equipment is on track" = we have bankable technology from quality suppliers. ✓

---

### Component: SOLAR_DESIGN
**Type**: Core

**Addresses**: Solar system design—layout, DC/AC ratio, shading analysis, and installation-specific issues.

**Representative risks**: DC/AC ratio too aggressive; shade analysis not completed; row spacing causes shading; rooftop structural assessment not completed.

**Evidence source**: Engineering design, independent engineer review

**Magnitude**: revenue ($/year)

**Coherence test**: "Solar design is on track" = the system is designed to perform as modeled. ✓

---

### Component: SOLAR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across solar—are solar-specific risks adequately addressed?

---

## Topic: WIND

**What this covers**: Wind-specific technology risks

### Component: WIND_EQUIPMENT
**Type**: Core

**Addresses**: Wind turbine selection—model, manufacturer, availability guarantees, and component reliability.

**Representative risks**: Turbine model not finalized; manufacturer not top-tier; availability guarantees inadequate; gearbox failure risk.

**Counterparty**: Turbine supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Wind equipment is on track" = we have bankable turbines from a quality manufacturer. ✓

---

### Component: WIND_ASSESSMENT
**Type**: Core

**Addresses**: Wind-specific resource characterization—wake losses, turbulence, wind shear, icing, and extreme events.

**Representative risks**: Wake losses underestimated; turbulence underestimated; wind shear assumptions incorrect; icing not modeled.

**Evidence source**: Wind studies, met tower data, third-party assessment

**Magnitude**: revenue ($/year)

**Coherence test**: "Wind assessment is on track" = site-specific wind conditions are understood. ✓

---

### Component: WIND_SITING
**Type**: Core

**Addresses**: Wind-specific siting requirements—FAA, radar, noise, shadow flicker, and setbacks.

**Representative risks**: FAA determination not obtained; radar interference concerns; noise studies not completed; shadow flicker not analyzed.

**Magnitude**: structural

**Coherence test**: "Wind siting is on track" = location-specific constraints are resolved. ✓

---

### Component: OFFSHORE_SPECIFIC
**Type**: Core

**Addresses**: Offshore wind-specific risks—foundation design, vessel availability, marine surveys, and offshore logistics.

**Representative risks**: Foundation design unproven; Jones Act vessel availability constrained; marine mammal surveys not completed.

**Magnitude**: capital_cost ($)

**Coherence test**: "Offshore-specific risks are on track" = offshore challenges are addressed. ✓

**Routing**: Offshore wind only

---

### Component: WIND_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across wind—are wind-specific risks adequately addressed?

---

## Topic: STORAGE

**What this covers**: Battery storage-specific risks

### Component: BATTERY_TECHNOLOGY
**Type**: Core

**Addresses**: Battery system selection—chemistry, supplier, performance guarantees, and thermal management.

**Representative risks**: Chemistry unproven; cell supplier not identified; capacity guarantee inadequate; efficiency assumptions too high.

**Counterparty**: Battery supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Battery technology is on track" = we have bankable battery technology. ✓

---

### Component: BATTERY_SAFETY
**Type**: Core

**Addresses**: Battery safety compliance—fire suppression, NFPA 855, thermal management, setbacks, and emergency response.

**Representative risks**: Fire suppression not designed; NFPA 855 compliance not confirmed; safety setbacks not met; emergency plan required.

**Magnitude**: structural

**Coherence test**: "Battery safety is on track" = safety requirements are met. ✓

---

### Component: STORAGE_REVENUE
**Type**: Core

**Addresses**: Storage revenue model—revenue stacking, capacity market, tolling, dispatch, and grid services.

**Representative risks**: Revenue stacking unproven; capacity market participation not confirmed; dispatch strategy unclear; grid service requirements not met.

**Magnitude**: revenue ($/year)

**Coherence test**: "Storage revenue is on track" = we have a credible plan to make money with storage. ✓

---

### Component: STORAGE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across storage—are storage-specific risks adequately addressed?

---

## Topic: BIOGAS

**What this covers**: Landfill gas and anaerobic digester-specific risks

### Component: GAS_RESOURCE
**Type**: Core

**Addresses**: Biogas/LFG resource availability—production rates, composition, decline curves, and competing uses.

**Representative risks**: LFG production declining; methane content low; gas composition variable; landfill closure imminent.

**Evidence source**: Gas studies, production history

**Magnitude**: revenue ($/year)

**Coherence test**: "Gas resource is on track" = we have a credible gas supply. ✓

---

### Component: GAS_RIGHTS
**Type**: Core

**Addresses**: Rights to the gas—gas rights agreement, landfill/farm operator relationship, and regulatory compliance.

**Representative risks**: Gas rights agreement not executed; landfill operator relationship contentious; EPA violations exist; RIN pathway challenged.

**Counterparty**: Landfill operator / Farm owner

**Magnitude**: revenue ($/year)

**Coherence test**: "Gas rights are on track" = we have secure rights to the gas. ✓

---

### Component: GAS_PROCESSING
**Type**: Core

**Addresses**: Gas collection and treatment—collection efficiency, contaminant treatment, and equipment tolerance.

**Representative risks**: Collection efficiency below design; siloxane treatment not budgeted; H2S exceeds tolerance; condensate management inadequate.

**Magnitude**: capital_cost ($)

**Coherence test**: "Gas processing is on track" = we can capture and clean the gas. ✓

---

### Component: FEEDSTOCK (AD only)
**Type**: Core

**Addresses**: Digester feedstock supply—agreements, quality, pricing, and backup sources.

**Representative risks**: Feedstock supply not secured; quality variable; pricing volatile; no backup sources.

**Counterparty**: Feedstock suppliers

**Magnitude**: revenue ($/year)

**Coherence test**: "Feedstock is on track" = we have reliable input supply. ✓

**Routing**: Anaerobic digester only

---

### Component: DIGESTATE (AD only)
**Type**: Core

**Addresses**: Digester output disposal—offtake agreements, disposal costs, and nutrient management.

**Representative risks**: Digestate offtake not secured; disposal costs underestimated; nutrient management not approved.

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Digestate is on track" = we have a plan for digester outputs. ✓

**Routing**: Anaerobic digester only

---

### Component: RNG_PATHWAY (RNG only)
**Type**: Core

**Addresses**: Renewable natural gas pathway—upgrading, pipeline injection, and credit pathways.

**Representative risks**: Upgrading costs underestimated; purity requirements not achievable; injection agreement not secured; LCFS not confirmed.

**Magnitude**: revenue ($/year)

**Coherence test**: "RNG pathway is on track" = we can get clean gas into the pipeline. ✓

**Routing**: RNG projects only

---

### Component: BIOGAS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across biogas—are biogas-specific risks adequately addressed?

---

## Topic: HYBRID

**What this covers**: Co-located and hybrid project integration

### Component: HYBRID_INTEGRATION
**Type**: Core

**Addresses**: Multi-technology project integration—regulatory treatment, dispatch optimization, cost allocation, and operating agreements.

**Representative risks**: Interconnection treatment unclear; dispatch optimization unclear; cost allocation disputed; operating agreement not executed.

**Magnitude**: structural

**Coherence test**: "Hybrid integration is on track" = co-location issues are resolved. ✓

**Routing**: Hybrid/co-located projects only

---

### Component: HYBRID_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across hybrid—is co-location value captured?

---

## Topic: COMMUNITY_SOLAR

**What this covers**: Community solar-specific risks

### Component: SUBSCRIBER_MANAGEMENT
**Type**: Core

**Addresses**: Community solar subscriber model—acquisition strategy, churn, and program compliance.

**Representative risks**: Subscriber acquisition not planned; churn not modeled; low-income requirements not met.

**Magnitude**: revenue ($/year)

**Coherence test**: "Subscriber management is on track" = we can fill and keep the subscriber book. ✓

**Routing**: Community solar only

---

### Component: COMMUNITY_SOLAR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across community solar—is the subscriber model viable?

---

## Topic: PROJECT

**What this covers**: Cross-topic integration

### Component: PROJECT_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-topic integration—does the overall project have a clear path to successful financing and operation?

---

## Summary

| Metric | Count |
|--------|-------|
| Topics | 16 |
| Core Components | 47 |
| Synthesis Components | 16 |
| Total Components | 63 |

## Magnitude Classification

### Magnitude-Relevant

| Category | Components | Unit |
|----------|------------|------|
| revenue | RESOURCE_ASSESSMENT, PRODUCTION_ESTIMATE, POWER_PURCHASE, REC_SALES, MERCHANT_EXPOSURE, SOLAR_DESIGN, WIND_ASSESSMENT, GAS_RESOURCE, GAS_RIGHTS, FEEDSTOCK, RNG_PATHWAY, STORAGE_REVENUE, SUBSCRIBER_MANAGEMENT | $/year |
| capital_in | CONSTRUCTION_FINANCING, TERM_DEBT, SPONSOR_EQUITY, TAX_CREDITS, TAX_EQUITY | $ |
| capital_cost | SITE_SUITABILITY, CONTAMINATION, ENVIRONMENTAL_MITIGATION, EPC_CONTRACTOR, CONSTRUCTION_BUDGET, EQUIPMENT, GRID_STUDIES, INTERCONNECTION_AGREEMENT, GRID_INFRASTRUCTURE, DECOMMISSIONING, SOLAR_EQUIPMENT, WIND_EQUIPMENT, OFFSHORE_SPECIFIC, BATTERY_TECHNOLOGY, GAS_PROCESSING | $ |
| operating_cost | LAND_RIGHTS, OM_PROVIDER, LIFECYCLE_COSTS, DIGESTATE | $/year |

### Structural

All other core components + all SYNTHESIS components

## Routing

| Component | Applies To |
|-----------|------------|
| SOLAR_EQUIPMENT, SOLAR_DESIGN | Solar |
| WIND_EQUIPMENT, WIND_ASSESSMENT, WIND_SITING | Wind |
| OFFSHORE_SPECIFIC | Offshore Wind |
| BATTERY_TECHNOLOGY, BATTERY_SAFETY, STORAGE_REVENUE | Storage |
| GAS_RESOURCE, GAS_RIGHTS, GAS_PROCESSING | LFG and Biogas |
| FEEDSTOCK, DIGESTATE | Anaerobic Digester |
| RNG_PATHWAY | RNG projects |
| HYBRID_INTEGRATION | Hybrid/Co-located |
| SUBSCRIBER_MANAGEMENT | Community Solar |
| All other components | All project types |

## Key Design Decisions

| Decision | Rationale |
|----------|-----------|
| Split LAND_RIGHTS from SITE_ACCESS from TITLE | Different counterparties and evidence sources (#8) |
| Combined species + cultural into PROTECTED_RESOURCES | Same regulatory pathway, same "survey → permit" lifecycle (#4) |
| Split CONSTRUCTION_PERMITS from LAND_USE_ENTITLEMENTS | Different agencies, different PM tracking (#6) |
| Single CONTAMINATION component | One domain concept, one evidence source (Phase I/II) (#4) |
| Split TAX_CREDITS from TAX_EQUITY | Credits = qualification, Tax equity = investor relationship (#8) |
| Combined schedule-related risks into CONSTRUCTION_SCHEDULE | "Schedule is on track" covers all timeline concerns (#4) |
| Single GAS_RESOURCE for both LFG and AD | Same domain concept (gas availability), split at FEEDSTOCK/DIGESTATE where they differ (#7, #8) |
