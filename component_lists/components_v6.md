# Component Taxonomy v6

## Changes from v5

**Criteria applied**: component_criteria_v2.yaml
- **#6 emphasized**: "Coherent Under One Heading" — favor consolidation
- **#8 de-emphasized**: Components "may" split only when failure modes, counterparties, AND evidence sources ALL differ

| Consolidation | Components Merged | Rationale |
|---------------|-------------------|-----------|
| LAND_CONTROL | LAND_RIGHTS + TITLE | Both about legal control of land |
| SITE_CHARACTERISTICS | SITE_ACCESS + SITE_SUITABILITY + SITE_CONSTRAINTS | All about physical/regulatory fit of site |
| PROTECTED_RESOURCES | BIOLOGICAL_RESOURCES + CULTURAL_RESOURCES | Same workstream: surveys + agency consultation |
| LOCAL_APPROVALS | LAND_USE_ENTITLEMENTS + CONSTRUCTION_PERMITS | Both local government approvals |
| RESOURCE | RESOURCE_ASSESSMENT + PRODUCTION_ESTIMATE | One workstream: data → output forecast |
| CONTRACTED_REVENUE | POWER_PURCHASE + REC_SALES | Both revenue contracts with offtakers |
| DEBT_FINANCING | CONSTRUCTION_FINANCING + TERM_DEBT | All debt, same lender relationships |
| EQUITY | SPONSOR_EQUITY + TAX_EQUITY | All equity sources |
| EPC_EXECUTION | EPC_CONTRACTOR + CONSTRUCTION_BUDGET + CONSTRUCTION_SCHEDULE + COMPLETION_GUARANTEES | All EPC workstream |
| GRID_CONNECTION | GRID_STUDIES + INTERCONNECTION_AGREEMENT + GRID_INFRASTRUCTURE | All project delivery for grid |
| OPERATIONS_CONTRACTS | OM_PROVIDER + WARRANTIES | Counterparty-based operations |
| LIFECYCLE_PLANNING | MAINTENANCE_RESERVES + DECOMMISSIONING | Long-term financial planning |
| INSURANCE | CONSTRUCTION_INSURANCE + OPERATIONS_INSURANCE | Same counterparty, same workstream |
| LEGAL_EXPOSURE | LITIGATION + TRADE_COMPLIANCE | Both legal/regulatory risk exposure |
| SOLAR_TECHNOLOGY | SOLAR_EQUIPMENT + SOLAR_DESIGN | Solar technology workstream |
| WIND_TECHNOLOGY | WIND_EQUIPMENT + WIND_ASSESSMENT + WIND_SITING | Land-based wind workstream |
| BATTERY_SYSTEM | BATTERY_TECHNOLOGY + BATTERY_SAFETY | Battery technology workstream |
| LFG_SUPPLY | LFG_RESOURCE + LFG_RIGHTS | Gas availability and rights |
| DIGESTER_OPERATIONS | FEEDSTOCK_SUPPLY + DIGESTATE_MANAGEMENT + DIGESTER_SYSTEM | Digester operations workstream |

---

## Topic: SITE

**What this covers**: Do we have secure rights to suitable land?

### Component: LAND_CONTROL
**Type**: Core

**Addresses**: Legal control of the project site—lease/purchase agreements, title, liens, encumbrances, mineral rights, and boundaries.

**Representative risks**: Site control doesn't extend through operations; title has liens; mineral rights create risk; boundary disputes; decommissioning obligations unclear.

**Counterparty**: Landowner, title company

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Land control is on track" = we have clear, secure legal control of the site. ✓

---

### Component: SITE_CHARACTERISTICS
**Type**: Core

**Addresses**: Physical attributes and constraints of the site—access, topography, soils, wetlands, flood risk, setbacks, height limits, and buffers.

**Representative risks**: Access roads not in place; easements insufficient; topography limits usable area; setbacks reduce buildable area; flood zone issues.

**Evidence source**: Engineering studies, surveys, local ordinances

**Magnitude**: capital_cost ($)

**Coherence test**: "Site characteristics are on track" = we can physically access and build on this land. ✓

---

### Component: SITE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across site—do land control and site characteristics form a coherent package?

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

**Addresses**: Protected species, habitats, and cultural resources—endangered species surveys, wetland delineation, archaeological surveys, Section 106 review, tribal consultation.

**Representative risks**: Endangered species present; wetland delineation not completed; archaeological surveys required; tribal consultation not completed; sacred sites affected.

**Evidence source**: Biological surveys, cultural surveys, USFWS, SHPO, tribal consultation

**Magnitude**: structural

**Coherence test**: "Protected resources are on track" = species, wetland, and cultural issues are identified with a path to compliance. ✓

---

### Component: ENVIRONMENTAL_MITIGATION
**Type**: Core

**Addresses**: Required mitigation measures—compensatory mitigation, monitoring, revegetation, mitigation banking.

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

### Component: LOCAL_APPROVALS
**Type**: Core

**Addresses**: Local government permits—zoning, variances, conditional use permits, site plan approval, building permits, grading permits.

**Representative risks**: Site not appropriately zoned; variance required; conditional use permit needed; building permits delayed; grading permit required.

**Counterparty**: Local planning authority, building department

**Magnitude**: structural

**Coherence test**: "Local approvals are on track" = we have (or will get) local permission to build. ✓

---

### Component: MAJOR_REVIEWS
**Type**: Core

**Addresses**: Significant government reviews—NEPA, CEQA, state environmental review, federal land permits.

**Representative risks**: NEPA review required but not completed; CEQA review required; BLM right-of-way required; tribal land lease required.

**Counterparty**: Federal/state agencies

**Magnitude**: structural

**Coherence test**: "Major reviews are on track" = big-picture government approval pathway is clear. ✓

---

### Component: PERMITTING_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across permitting—is the full entitlement pathway clear and achievable? Are timelines, conditions, and appeal risks manageable?

---

## Topic: RESOURCE

**What this covers**: Do we know what the project will produce?

### Component: RESOURCE
**Type**: Core

**Addresses**: Energy resource characterization and production forecast—data quality, site-specificity, availability, degradation, curtailment, losses, and P50/P90 scenarios.

**Representative risks**: No resource assessment exists; assessment not site-specific; availability assumptions not supported; degradation exceeds norms; P50/P90 not documented.

**Evidence source**: Resource reports, production models, third-party assessments

**Magnitude**: revenue ($/year)

**Coherence test**: "Resource is on track" = we have credible data on energy available and a defensible output forecast. ✓

---

### Component: RESOURCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across resource—do data and estimates form a consistent, conservative picture?

---

## Topic: OFFTAKE

**What this covers**: Who will buy what the project produces?

### Component: CONTRACTED_REVENUE
**Type**: Core

**Addresses**: Power and REC contracts—PPA and REC buyer identification, negotiation, execution, and key terms (price, term, curtailment, termination).

**Representative risks**: PPA counterparty not identified; no term sheet exists; PPA not signed; REC buyer not identified; REC contract not signed.

**Counterparty**: Power offtaker, REC buyer

**Magnitude**: revenue ($/year)

**Coherence test**: "Contracted revenue is on track" = we have (or are progressing toward) contracts to sell power and RECs. ✓

---

### Component: MERCHANT_EXPOSURE
**Type**: Core

**Addresses**: Uncontracted revenue risk—merchant share relative to debt service, price assumptions, basis risk, and curtailment exposure.

**Representative risks**: Merchant exposure too large relative to debt service; no independent price forecast; basis risk underestimated; curtailment exposure uncapped.

**Magnitude**: revenue ($/year)

**Coherence test**: "Merchant exposure is on track" = uncontracted revenue risk is understood and acceptable. ✓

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

### Component: DEBT_FINANCING
**Type**: Core

**Addresses**: Construction and term debt—lender relationships, commitments, amounts, maturity, draws, conversion, amortization, covenants, and reserves.

**Representative risks**: Construction loan not committed; amount insufficient; term lender has not indicated interest; DSCR below requirements; reserves not sized.

**Counterparty**: Construction lender, term lender

**Magnitude**: capital_in ($)

**Coherence test**: "Debt financing is on track" = we have (or are progressing toward) committed debt for construction and permanent financing. ✓

---

### Component: EQUITY
**Type**: Core

**Addresses**: Sponsor and tax equity—investor commitments, amounts, funding timelines, structure, and conditions precedent.

**Representative risks**: Equity investor has not committed; commitment not binding; tax equity investor not identified; flip structure unclear.

**Counterparty**: Equity investor, tax equity investor

**Magnitude**: capital_in ($)

**Coherence test**: "Equity is on track" = equity sources will fund when needed. ✓

---

### Component: TAX_CREDITS
**Type**: Core

**Addresses**: ITC/PTC qualification—technology eligibility, prevailing wage, domestic content, energy community, and timing.

**Representative risks**: Project doesn't qualify for ITC/PTC; prevailing wage not met; domestic content not achievable; placed-in-service timing at risk.

**Evidence source**: Tax advisor opinion

**Magnitude**: capital_in ($)

**Coherence test**: "Tax credits are on track" = we'll get the credits we're expecting. ✓

---

### Component: CAPITAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across capital—do sources cover uses? Do funding timelines align? Is there downside resilience?

---

## Topic: CONSTRUCTION

**What this covers**: Can we build it on time and on budget?

### Component: EPC_EXECUTION
**Type**: Core

**Addresses**: The EPC workstream—contractor selection and contract, financial stability, experience, budget, schedule, milestones, guarantees, LDs, and change procedures.

**Representative risks**: EPC contractor not selected; contractor lacks experience; budget lacks contingency; schedule not detailed; completion guarantees inadequate; delay LDs insufficient.

**Counterparty**: EPC contractor

**Magnitude**: capital_cost ($)

**Coherence test**: "EPC execution is on track" = we have a capable, contracted builder with a clear budget and schedule. ✓

---

### Component: EQUIPMENT
**Type**: Core

**Addresses**: Major equipment procurement—supplier identification, delivery timeline, cost lock-in, and supply chain.

**Representative risks**: Equipment suppliers not identified; long-lead equipment not secured; costs not locked; supply chain disruption risk.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Equipment is on track" = we can get what we need when we need it. ✓

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across construction—do EPC and equipment align for successful project delivery?

---

## Topic: INTERCONNECTION

**What this covers**: Can we connect to the grid?

### Component: GRID_CONNECTION
**Type**: Core

**Addresses**: Interconnection process and infrastructure—queue position, studies, agreement, substation, protection systems, metering, and upgrades.

**Representative risks**: Queue position not assigned; studies reveal issues; agreement not executed; cost responsibility unclear; substation cost overruns likely.

**Counterparty**: Utility/ISO

**Magnitude**: capital_cost ($)

**Coherence test**: "Grid connection is on track" = we have (or are progressing toward) a viable path to connect. ✓

---

### Component: GRID_COMPLIANCE
**Type**: Core

**Addresses**: Ongoing grid requirements—NERC CIP compliance, grid services, reactive power, settlement, and transmission charges.

**Representative risks**: Cybersecurity requirements not addressed; NERC CIP not planned; grid service requirements unclear; transmission charges underestimated.

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Grid compliance is on track" = we can meet ongoing grid requirements. ✓

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across interconnection—is the full grid pathway achievable on time and budget?

---

## Topic: OPERATIONS

**What this covers**: Is the project set up for long-term success?

### Component: OPERATIONS_CONTRACTS
**Type**: Core

**Addresses**: O&M and warranty coverage—provider identification and contract, experience, scope, cost escalation, warranty terms, and claims process.

**Representative risks**: O&M provider not identified; contract not executed; costs exceed benchmarks; warranty terms inadequate; claims process unclear.

**Counterparty**: O&M provider, equipment suppliers

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Operations contracts are on track" = we have capable, contracted operator and warranty coverage. ✓

---

### Component: LIFECYCLE_PLANNING
**Type**: Core

**Addresses**: Long-term financial planning—major maintenance reserves, augmentation strategy, spare parts, decommissioning costs, bonding, and salvage.

**Representative risks**: Major maintenance reserve not planned; augmentation costs not budgeted; decommissioning bond not in place; salvage value overestimated.

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Lifecycle planning is on track" = we've funded long-term maintenance and end-of-life. ✓

---

### Component: OPERATIONS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across operations—is the project set up for successful long-term operations?

---

## Topic: INSURANCE

**What this covers**: Is risk adequately transferred?

### Component: INSURANCE
**Type**: Core

**Addresses**: Construction and operations insurance—builder's risk, delay in startup, property, business interruption, liability, and specialty coverage.

**Representative risks**: Builder's risk not in place; DSU coverage inadequate; property insurance not in place; BI coverage inadequate; deductibles too high.

**Counterparty**: Insurers

**Magnitude**: structural

**Coherence test**: "Insurance is on track" = risks are covered through project lifecycle. ✓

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

### Component: LEGAL_EXPOSURE
**Type**: Core

**Addresses**: Legal and trade risks—pending litigation, IP exposure, tariffs, UFLPA compliance, and customs.

**Representative risks**: Litigation pending or threatened; patent infringement exposure; import duties not budgeted; forced labor compliance not documented.

**Counterparty**: Courts, customs, trade authorities

**Magnitude**: capital_cost ($)

**Coherence test**: "Legal exposure is on track" = no pending legal or trade threats. ✓

---

### Component: LEGAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across legal—are contracts complete and legal risks mitigated?

---

## Topic: SOLAR

**What this covers**: Solar-specific technology risks

### Component: SOLAR_TECHNOLOGY
**Type**: Core

**Addresses**: Solar technology and design—modules, inverters, trackers, manufacturer quality, layout, DC/AC ratio, shading, and installation-specific issues.

**Representative risks**: Module manufacturer not Tier 1; technology unproven; DC/AC ratio too aggressive; shade analysis not completed; rooftop structural assessment incomplete.

**Counterparty**: Module/inverter/tracker suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Solar technology is on track" = we have bankable technology designed to perform as modeled. ✓

---

### Component: SOLAR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across solar—are solar-specific risks adequately addressed?

---

## Topic: WIND

**What this covers**: Wind-specific technology risks

### Component: WIND_TECHNOLOGY
**Type**: Core

**Addresses**: Wind turbine selection and siting—model, manufacturer, availability guarantees, wake losses, turbulence, FAA, radar, noise, and shadow flicker.

**Representative risks**: Turbine model not finalized; manufacturer not top-tier; wake losses underestimated; FAA determination not obtained; noise studies incomplete.

**Counterparty**: Turbine supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Wind technology is on track" = we have bankable turbines with site-specific conditions understood. ✓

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

### Component: BATTERY_SYSTEM
**Type**: Core

**Addresses**: Battery technology and safety—chemistry, supplier, performance guarantees, thermal management, fire suppression, NFPA 855, and emergency response.

**Representative risks**: Chemistry unproven; cell supplier not identified; capacity guarantee inadequate; fire suppression not designed; NFPA 855 compliance not confirmed.

**Counterparty**: Battery supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Battery system is on track" = we have bankable, safe battery technology. ✓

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

## Topic: LANDFILL_GAS

**What this covers**: Landfill gas-specific risks

### Component: LFG_SUPPLY
**Type**: Core

**Addresses**: Landfill gas availability and rights—production rates, decline curves, methane content, gas rights agreement, landfill operator relationship, and EPA compliance.

**Representative risks**: LFG production declining; methane content low; gas rights agreement not executed; landfill operator contentious; landfill has EPA violations.

**Counterparty**: Landfill operator

**Magnitude**: revenue ($/year)

**Coherence test**: "LFG supply is on track" = we have a credible, secure gas supply from the landfill. ✓

---

### Component: LFG_PROCESSING
**Type**: Core

**Addresses**: Gas collection and treatment—collection system efficiency, siloxane/H2S treatment, and condensate management.

**Representative risks**: Collection efficiency below design; siloxane treatment not budgeted; H2S exceeds tolerance; settlement damages infrastructure.

**Magnitude**: capital_cost ($)

**Coherence test**: "LFG processing is on track" = we can capture and clean the landfill gas. ✓

---

### Component: LFG_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across LFG—is the landfill gas project viable?

---

## Topic: DIGESTER

**What this covers**: Anaerobic digester-specific risks

### Component: DIGESTER_OPERATIONS
**Type**: Core

**Addresses**: Digester inputs, system, and outputs—feedstock supply and quality, process stability, heating, biogas handling, digestate offtake, and nutrient management.

**Representative risks**: Feedstock supply not secured; quality variable; process stability uncertain; digestate offtake not secured; nutrient management plan not approved.

**Counterparty**: Feedstock suppliers, digestate offtakers

**Magnitude**: operating_cost ($/year)

**Coherence test**: "Digester operations are on track" = we have reliable inputs, a working system, and a plan for outputs. ✓

---

### Component: RNG_PATHWAY
**Type**: Core

**Addresses**: Renewable natural gas pathway—upgrading, pipeline injection, and credit pathways (LCFS, RINs).

**Representative risks**: Upgrading costs underestimated; purity requirements not achievable; injection agreement not secured; LCFS/RIN pathway not confirmed.

**Magnitude**: revenue ($/year)

**Coherence test**: "RNG pathway is on track" = we can get clean gas into the pipeline and get credits. ✓

**Routing**: RNG projects only

---

### Component: DIGESTER_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across digester—is the anaerobic digester project viable?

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

| Metric | v5 | v6 | Change |
|--------|----|----|--------|
| Topics | 20 | 20 | — |
| Core Components | 61 | 36 | -25 |
| Synthesis Components | 20 | 20 | — |
| Total Components | 81 | 56 | -25 |

## Consolidation Summary

| Topic | v5 Core | v6 Core | Consolidations |
|-------|---------|---------|----------------|
| SITE | 5 | 2 | LAND_CONTROL, SITE_CHARACTERISTICS |
| ENVIRONMENTAL | 4 | 3 | PROTECTED_RESOURCES |
| PERMITTING | 3 | 2 | LOCAL_APPROVALS |
| RESOURCE | 2 | 1 | RESOURCE |
| OFFTAKE | 4 | 3 | CONTRACTED_REVENUE |
| CAPITAL | 5 | 3 | DEBT_FINANCING, EQUITY |
| CONSTRUCTION | 5 | 2 | EPC_EXECUTION |
| INTERCONNECTION | 4 | 2 | GRID_CONNECTION |
| OPERATIONS | 4 | 2 | OPERATIONS_CONTRACTS, LIFECYCLE_PLANNING |
| INSURANCE | 2 | 1 | INSURANCE |
| SPONSOR | 2 | 2 | — |
| LEGAL | 3 | 2 | LEGAL_EXPOSURE |
| SOLAR | 2 | 1 | SOLAR_TECHNOLOGY |
| WIND | 4 | 2 | WIND_TECHNOLOGY |
| STORAGE | 3 | 2 | BATTERY_SYSTEM |
| LANDFILL_GAS | 3 | 2 | LFG_SUPPLY |
| DIGESTER | 4 | 2 | DIGESTER_OPERATIONS |
| HYBRID | 1 | 1 | — |
| COMMUNITY_SOLAR | 1 | 1 | — |
| PROJECT | 0 | 0 | — |

## Magnitude Classification

### Magnitude-Relevant

| Category | Components | Unit |
|----------|------------|------|
| revenue | RESOURCE, CONTRACTED_REVENUE, MERCHANT_EXPOSURE, STORAGE_REVENUE, LFG_SUPPLY, RNG_PATHWAY, SUBSCRIBER_MANAGEMENT | $/year |
| capital_in | DEBT_FINANCING, EQUITY, TAX_CREDITS | $ |
| capital_cost | SITE_CHARACTERISTICS, CONTAMINATION, ENVIRONMENTAL_MITIGATION, EPC_EXECUTION, EQUIPMENT, GRID_CONNECTION, SOLAR_TECHNOLOGY, WIND_TECHNOLOGY, OFFSHORE_SPECIFIC, BATTERY_SYSTEM, LFG_PROCESSING, LEGAL_EXPOSURE | $ |
| operating_cost | LAND_CONTROL, GRID_COMPLIANCE, OPERATIONS_CONTRACTS, LIFECYCLE_PLANNING, DIGESTER_OPERATIONS | $/year |

### Structural

All other core components + all SYNTHESIS components

## Routing

| Component | Applies To |
|-----------|------------|
| SOLAR_TECHNOLOGY | Solar |
| WIND_TECHNOLOGY | Wind (land-based) |
| OFFSHORE_SPECIFIC | Offshore Wind |
| BATTERY_SYSTEM, STORAGE_REVENUE | Storage |
| LFG_SUPPLY, LFG_PROCESSING | Landfill Gas |
| DIGESTER_OPERATIONS | Anaerobic Digester |
| RNG_PATHWAY | RNG projects |
| HYBRID_INTEGRATION | Hybrid/Co-located |
| SUBSCRIBER_MANAGEMENT | Community Solar |
| All other components | All project types |



