# Component Taxonomy v7

## Changes from v6

**Criteria applied**: component_criteria_v3.yaml
- **#10 revised**: "Topics are project finance workstreams that every project engages with"
- Technology-specific topics dissolved; their components redistributed to cross-cutting topics

| v6 Topic | Action | New Home |
|----------|--------|----------|
| SOLAR | Dissolved | RESOURCE (resource), CONSTRUCTION (equipment) |
| WIND | Dissolved | RESOURCE (resource), CONSTRUCTION (equipment) |
| STORAGE | Dissolved | CONSTRUCTION (equipment), OFFTAKE (revenue) |
| LANDFILL_GAS | Dissolved | RESOURCE (supply), CONSTRUCTION (processing) |
| DIGESTER | Dissolved | RESOURCE (feedstock), OFFTAKE (RNG pathway) |
| HYBRID | Dissolved | INTERCONNECTION (colocation) |
| COMMUNITY_SOLAR | Dissolved | OFFTAKE (subscribers) |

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

**Addresses**: Local government permits—zoning, variances, conditional use permits, site plan approval, building permits, grading permits, and technology-specific local requirements (FAA determinations, noise studies, NFPA 855).

**Representative risks**: Site not appropriately zoned; variance required; conditional use permit needed; building permits delayed; FAA determination not obtained; noise studies incomplete; fire safety compliance unclear.

**Counterparty**: Local planning authority, building department, FAA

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

**Addresses**: Integration across permitting—is the full entitlement pathway clear and achievable?

---

## Topic: RESOURCE

**What this covers**: Do we know what the project will produce?

### Component: RESOURCE_SOLAR
**Type**: Core

**Addresses**: Solar resource characterization and production—irradiance data, site-specificity, shading analysis, DC/AC ratio, bifacial assumptions, degradation, and P50/P90 scenarios.

**Representative risks**: No resource assessment exists; assessment not site-specific; shading analysis incomplete; DC/AC ratio aggressive; degradation exceeds norms; P50/P90 not documented.

**Evidence source**: Resource reports, production models, third-party assessments

**Magnitude**: revenue ($/year)

**Coherence test**: "Solar resource is on track" = we have credible data on solar energy available and a defensible output forecast. ✓

**Routing**: Solar projects

---

### Component: RESOURCE_WIND
**Type**: Core

**Addresses**: Wind resource characterization and production—wind speed data, met tower measurements, wake losses, turbulence, wind shear, icing, extreme events, and P50/P90 scenarios.

**Representative risks**: No resource assessment exists; met tower data insufficient; wake losses underestimated; turbulence underestimated; icing not modeled.

**Evidence source**: Wind studies, met tower data, third-party assessments

**Magnitude**: revenue ($/year)

**Coherence test**: "Wind resource is on track" = we have credible data on wind energy available and a defensible output forecast. ✓

**Routing**: Wind projects

---

### Component: RESOURCE_BIOGAS
**Type**: Core

**Addresses**: Biogas resource characterization—LFG production rates and decline curves, methane content, feedstock supply agreements, quality variability, and backup sources.

**Representative risks**: LFG production declining; methane content low; feedstock supply not secured; quality highly variable; single counterparty dependence.

**Evidence source**: Gas studies, production history, supply agreements

**Counterparty**: Landfill operator, feedstock suppliers

**Magnitude**: revenue ($/year)

**Coherence test**: "Biogas resource is on track" = we have credible, secure inputs for the project. ✓

**Routing**: Biogas projects (LFG and anaerobic digester)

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

### Component: OFFTAKE_STORAGE
**Type**: Core

**Addresses**: Storage revenue model—revenue stacking, capacity market participation, tolling agreements, dispatch optimization, and grid services.

**Representative risks**: Revenue stacking unproven; capacity market participation not confirmed; dispatch strategy unclear; grid service requirements not met.

**Magnitude**: revenue ($/year)

**Coherence test**: "Storage offtake is on track" = we have a credible plan to monetize storage. ✓

**Routing**: Storage projects

---

### Component: OFFTAKE_COMMUNITY
**Type**: Core

**Addresses**: Community solar subscriber model—acquisition strategy, churn assumptions, program compliance, and low-income requirements.

**Representative risks**: Subscriber acquisition not planned; churn not modeled; low-income requirements not met; program compliance unclear.

**Magnitude**: revenue ($/year)

**Coherence test**: "Community offtake is on track" = we can fill and keep the subscriber book. ✓

**Routing**: Community solar projects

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

**Coherence test**: "Debt financing is on track" = we have (or are progressing toward) committed debt. ✓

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

**Addresses**: Integration across capital—do sources cover uses? Do funding timelines align?

---

## Topic: CONSTRUCTION

**What this covers**: Can we build it on time and on budget?

### Component: EPC_EXECUTION
**Type**: Core

**Addresses**: The EPC workstream—contractor selection and contract, financial stability, experience, budget, schedule, milestones, guarantees, LDs, and change procedures.

**Representative risks**: EPC contractor not selected; contractor lacks experience; budget lacks contingency; schedule not detailed; completion guarantees inadequate.

**Counterparty**: EPC contractor

**Magnitude**: capital_cost ($)

**Coherence test**: "EPC execution is on track" = we have a capable, contracted builder with a clear budget and schedule. ✓

---

### Component: EQUIPMENT_SOLAR
**Type**: Core

**Addresses**: Solar equipment selection—modules, inverters, trackers, manufacturer quality, Tier 1 status, technology maturity, and installation-specific issues.

**Representative risks**: Module manufacturer not Tier 1; technology unproven at scale; bifacial assumptions aggressive; tracker reliability uncertain; rooftop structural assessment incomplete.

**Counterparty**: Module/inverter/tracker suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Solar equipment is on track" = we have bankable technology from quality suppliers. ✓

**Routing**: Solar projects

---

### Component: EQUIPMENT_WIND
**Type**: Core

**Addresses**: Wind equipment selection—turbine model, manufacturer quality, availability guarantees, component reliability, and offshore-specific requirements (foundations, vessels, marine logistics).

**Representative risks**: Turbine model not finalized; manufacturer not top-tier; availability guarantees inadequate; gearbox failure risk; foundation design unproven; Jones Act vessel availability constrained.

**Counterparty**: Turbine supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Wind equipment is on track" = we have bankable turbines from a quality manufacturer. ✓

**Routing**: Wind projects (land-based and offshore)

---

### Component: EQUIPMENT_STORAGE
**Type**: Core

**Addresses**: Battery equipment selection and safety—chemistry, cell supplier, performance guarantees, thermal management, fire suppression, NFPA 855 compliance, and emergency response.

**Representative risks**: Chemistry unproven; cell supplier not identified; capacity guarantee inadequate; fire suppression not designed; NFPA 855 compliance not confirmed.

**Counterparty**: Battery supplier

**Magnitude**: capital_cost ($)

**Coherence test**: "Storage equipment is on track" = we have bankable, safe battery technology. ✓

**Routing**: Storage projects

---

### Component: EQUIPMENT_BIOGAS
**Type**: Core

**Addresses**: Biogas equipment selection—gas collection systems, siloxane/H2S treatment, condensate management, digester design, heating requirements, and biogas handling.

**Representative risks**: Collection efficiency below design; siloxane treatment not budgeted; H2S exceeds tolerance; digester design doesn't match feedstock; biogas storage insufficient.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Coherence test**: "Biogas equipment is on track" = we can capture, clean, and process the gas. ✓

**Routing**: Biogas projects (LFG and anaerobic digester)

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across construction—do EPC and equipment align for successful project delivery?

---

## Topic: INTERCONNECTION

**What this covers**: Can we connect to the grid (or pipeline)?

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

### Component: PIPELINE_INJECTION
**Type**: Core

**Addresses**: RNG pipeline interconnection—upgrading to pipeline quality, injection agreement, metering, and credit pathway registration (LCFS, RINs).

**Representative risks**: Upgrading costs underestimated; purity requirements not achievable; injection agreement not secured; LCFS/RIN pathway not confirmed.

**Counterparty**: Pipeline operator

**Magnitude**: revenue ($/year)

**Coherence test**: "Pipeline injection is on track" = we can get clean gas into the pipeline and get credits. ✓

**Routing**: RNG projects

---

### Component: COLOCATION_INTEGRATION
**Type**: Core

**Addresses**: Hybrid/co-located project integration—regulatory treatment, interconnection treatment, dispatch optimization, cost allocation, and operating agreements.

**Representative risks**: Interconnection treatment unclear; dispatch optimization unclear; cost allocation disputed; operating agreement not executed.

**Magnitude**: structural

**Coherence test**: "Colocation integration is on track" = co-location issues are resolved. ✓

**Routing**: Hybrid/co-located projects

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Integration across interconnection—is the full connection pathway achievable on time and budget?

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

**Addresses**: Long-term financial planning—major maintenance reserves, augmentation strategy (storage), spare parts, decommissioning costs, bonding, and salvage.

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

## Topic: PROJECT

**What this covers**: Cross-topic integration

### Component: PROJECT_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-topic integration—does the overall project have a clear path to successful financing and operation?

---

## Summary

| Metric | v6 | v7 | Change |
|--------|----|----|--------|
| Topics | 20 | 13 | -7 |
| Core Components | 36 | 34 | -2 |
| Synthesis Components | 20 | 13 | -7 |
| Total Components | 56 | 47 | -9 |

## Topic Changes

| v6 Topics | v7 Status |
|-----------|-----------|
| SITE | Kept |
| ENVIRONMENTAL | Kept |
| PERMITTING | Kept |
| RESOURCE | Kept (now has routed components) |
| OFFTAKE | Kept (now has routed components) |
| CAPITAL | Kept |
| CONSTRUCTION | Kept (now has routed components) |
| INTERCONNECTION | Kept (now has routed components) |
| OPERATIONS | Kept |
| INSURANCE | Kept |
| SPONSOR | Kept |
| LEGAL | Kept |
| PROJECT | Kept |
| SOLAR | **Dissolved** → RESOURCE, CONSTRUCTION |
| WIND | **Dissolved** → RESOURCE, CONSTRUCTION |
| STORAGE | **Dissolved** → CONSTRUCTION, OFFTAKE |
| LANDFILL_GAS | **Dissolved** → RESOURCE, CONSTRUCTION |
| DIGESTER | **Dissolved** → RESOURCE, CONSTRUCTION, OFFTAKE, INTERCONNECTION |
| HYBRID | **Dissolved** → INTERCONNECTION |
| COMMUNITY_SOLAR | **Dissolved** → OFFTAKE |

## Routing Summary

| Component | Applies To |
|-----------|------------|
| RESOURCE_SOLAR | Solar |
| RESOURCE_WIND | Wind |
| RESOURCE_BIOGAS | LFG, Anaerobic Digester |
| EQUIPMENT_SOLAR | Solar |
| EQUIPMENT_WIND | Wind (land-based and offshore) |
| EQUIPMENT_STORAGE | Storage |
| EQUIPMENT_BIOGAS | LFG, Anaerobic Digester |
| OFFTAKE_STORAGE | Storage |
| OFFTAKE_COMMUNITY | Community Solar |
| PIPELINE_INJECTION | RNG |
| COLOCATION_INTEGRATION | Hybrid/Co-located |
| All other components | All project types |

## Magnitude Classification

### Magnitude-Relevant

| Category | Components | Unit |
|----------|------------|------|
| revenue | RESOURCE_SOLAR, RESOURCE_WIND, RESOURCE_BIOGAS, CONTRACTED_REVENUE, MERCHANT_EXPOSURE, OFFTAKE_STORAGE, OFFTAKE_COMMUNITY, PIPELINE_INJECTION | $/year |
| capital_in | DEBT_FINANCING, EQUITY, TAX_CREDITS | $ |
| capital_cost | SITE_CHARACTERISTICS, CONTAMINATION, ENVIRONMENTAL_MITIGATION, EPC_EXECUTION, EQUIPMENT_SOLAR, EQUIPMENT_WIND, EQUIPMENT_STORAGE, EQUIPMENT_BIOGAS, GRID_CONNECTION, LEGAL_EXPOSURE | $ |
| operating_cost | LAND_CONTROL, GRID_COMPLIANCE, OPERATIONS_CONTRACTS, LIFECYCLE_PLANNING | $/year |

### Structural

All other core components + all SYNTHESIS components



