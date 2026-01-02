# Component Taxonomy v11

## Topic: SITE

**Scope**: Do we have secure rights to suitable land with understood conditions?

### Component: LAND_CONTROL
**Type**: Core

**Addresses**: Legal control of the project site—lease/purchase agreements, title, liens, encumbrances, mineral rights, and boundaries.

**Representative risks**: Site control doesn't extend through operations; title has liens; mineral rights create risk; boundary disputes; decommissioning obligations unclear.

**Counterparty**: Landowner, title company

**Magnitude**: operating_cost ($/year)

---

### Component: SITE_CHARACTERISTICS
**Type**: Core

**Addresses**: Physical attributes and constraints of the site—access, topography, soils, wetlands, flood risk, setbacks, height limits, and buffers.

**Representative risks**: Access roads not in place; easements insufficient; topography limits usable area; setbacks reduce buildable area; flood zone issues.

**Magnitude**: capital_cost ($)

---

### Component: ENVIRONMENTAL_STUDIES
**Type**: Core

**Addresses**: Environmental due diligence—Phase I/II ESA, contamination, brownfield conditions, endangered species surveys, wetland delineation, archaeological surveys, Section 106 review, tribal consultation, and required mitigation measures.

**Representative risks**: Phase I identified RECs; Phase II investigation needed; contamination requires remediation; endangered species present; wetland delineation not completed; archaeological surveys required; tribal consultation not completed; mitigation measures costly.

**Magnitude**: capital_cost ($)

---

### Component: SITE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within SITE

---

## Topic: PERMITTING

**Scope**: Do we have the required government approvals?

### Component: LOCAL_APPROVALS
**Type**: Core

**Addresses**: Local government permits—zoning, variances, conditional use permits, site plan approval, building permits, grading permits, and technology-specific local requirements.

**Representative risks**: Site not appropriately zoned; variance required; conditional use permit needed; building permits delayed; FAA determination not obtained; noise studies incomplete.

**Counterparty**: Local planning authority, building department

**Magnitude**: structural

---

### Component: MAJOR_REVIEWS
**Type**: Core

**Addresses**: Significant government reviews—NEPA, CEQA, state environmental review, federal land permits.

**Representative risks**: NEPA review required but not completed; CEQA review required; BLM right-of-way required; tribal land lease required.

**Counterparty**: Federal/state agencies

**Magnitude**: structural

---

### Component: PERMITTING_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within PERMITTING

---

## Topic: RESOURCE

**Scope**: Do we know what the project will produce?

### Component: RESOURCE_SOLAR
**Type**: Core

**Addresses**: Solar resource characterization and production—irradiance data, site-specificity, shading analysis, DC/AC ratio, bifacial assumptions, degradation, and P50/P90 scenarios.

**Representative risks**: No resource assessment exists; assessment not site-specific; shading analysis incomplete; DC/AC ratio aggressive; degradation exceeds norms; P50/P90 not documented.

**Magnitude**: revenue ($/year)

**Routing**: Solar projects

---

### Component: RESOURCE_WIND
**Type**: Core

**Addresses**: Wind resource characterization and production—wind speed data, met tower measurements, wake losses, turbulence, wind shear, icing, extreme events, and P50/P90 scenarios.

**Representative risks**: No resource assessment exists; met tower data insufficient; wake losses underestimated; turbulence underestimated; icing not modeled.

**Magnitude**: revenue ($/year)

**Routing**: Wind projects

---

### Component: RESOURCE_LFG
**Type**: Core

**Addresses**: Landfill gas resource characterization—LFG production rates, decline curves, methane content, collection efficiency, and gas rights.

**Representative risks**: LFG production declining faster than modeled; methane content low or variable; collection efficiency below projections; gas rights disputed.

**Counterparty**: Landfill operator

**Magnitude**: revenue ($/year)

**Routing**: LFG projects

---

### Component: RESOURCE_DIGESTER
**Type**: Core

**Addresses**: Anaerobic digester resource characterization—feedstock supply agreements, quality and quantity variability, backup sources, and methane yield.

**Representative risks**: Feedstock supply not secured; quality highly variable; single counterparty dependence; backup sources unavailable; methane yield below projections.

**Counterparty**: Feedstock suppliers

**Magnitude**: revenue ($/year)

**Routing**: Anaerobic digester projects

---

### Component: RESOURCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within RESOURCE

---

## Topic: OFFTAKE

**Scope**: Who will buy what the project produces?

### Component: PPA_CONTRACT
**Type**: Core

**Addresses**: Power purchase agreement—offtaker identification, negotiation, execution, and key terms (price, term, curtailment, termination, credit support).

**Representative risks**: Offtaker not identified; no term sheet exists; PPA not signed; term insufficient for debt amortization; curtailment provisions unfavorable; termination provisions too broad.

**Counterparty**: Power offtaker

**Magnitude**: revenue ($/year)

---

### Component: REC_CONTRACT
**Type**: Core

**Addresses**: Environmental credit contracts—REC buyer identification, negotiation, execution, and key terms (price, term, vintage requirements, delivery obligations).

**Representative risks**: REC buyer not identified; contract not signed; price not locked; term mismatched with PPA; delivery obligations unclear.

**Counterparty**: REC buyer

**Magnitude**: revenue ($/year)

**Routing**: Projects with material environmental credit revenue

---

### Component: MERCHANT_EXPOSURE
**Type**: Core

**Addresses**: Uncontracted revenue risk—merchant share relative to debt service, price assumptions, basis risk, and curtailment exposure.

**Representative risks**: Merchant exposure too large relative to debt service; no independent price forecast; basis risk underestimated; curtailment exposure uncapped.

**Magnitude**: revenue ($/year)

---

### Component: OFFTAKER_CREDIT
**Type**: Core

**Addresses**: Creditworthiness of revenue counterparties—offtaker credit, guarantees, collateral, credit enhancement.

**Representative risks**: Offtaker credit enhancement not in place; parent guarantee not obtained; counterparty credit deteriorates.

**Magnitude**: structural

---

### Component: OFFTAKE_STORAGE
**Type**: Core

**Addresses**: Storage revenue model—revenue stacking, capacity market participation, tolling agreements, dispatch optimization, and grid services.

**Representative risks**: Revenue stacking unproven; capacity market participation not confirmed; dispatch strategy unclear; grid service requirements not met.

**Magnitude**: revenue ($/year)

**Routing**: Storage projects

---

### Component: OFFTAKE_COMMUNITY
**Type**: Core

**Addresses**: Community solar subscriber model—acquisition strategy, churn assumptions, program compliance, and low-income requirements.

**Representative risks**: Subscriber acquisition not planned; churn not modeled; low-income requirements not met; program compliance unclear.

**Magnitude**: revenue ($/year)

**Routing**: Community solar projects

---

### Component: OFFTAKE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within OFFTAKE

---

## Topic: CAPITAL

**Scope**: Where does the money come from, and is the deal bankable?

### Component: CONSTRUCTION_DEBT
**Type**: Core

**Addresses**: Construction-period debt—lender identification, commitment, amount, maturity, interest rate, draws, conditions precedent, and conversion terms.

**Representative risks**: Construction loan not committed; amount insufficient; maturity doesn't cover build + buffer; drawdown conditions onerous; interest not capitalized; conversion to perm unclear.

**Counterparty**: Construction lender

**Magnitude**: capital_in ($)

---

### Component: TERM_DEBT
**Type**: Core

**Addresses**: Permanent/term debt—lender identification, commitment, amount, maturity, amortization, DSCR requirements, covenants, and reserves.

**Representative risks**: Term lender has not indicated interest; commitment letter not signed; DSCR below requirements; covenants not achievable; reserves not sized; balloon creates refinancing risk.

**Counterparty**: Term lender

**Magnitude**: capital_in ($)

---

### Component: SPONSOR_EQUITY
**Type**: Core

**Addresses**: Sponsor/developer equity—investor identification, commitment, amount, funding timeline, and conditions.

**Representative risks**: Equity investor has not committed; commitment not binding; funding timeline misaligned with schedule; conditions precedent outside control.

**Counterparty**: Sponsor, equity investor

**Magnitude**: capital_in ($)

---

### Component: TAX_EQUITY
**Type**: Core

**Addresses**: Tax equity investment—investor identification, commitment, structure (partnership flip, sale-leaseback, inverted lease), allocation, and conditions precedent.

**Representative risks**: Tax equity investor not identified; commitment not binding; flip structure unclear; allocation disputes; IRS safe harbor concerns.

**Counterparty**: Tax equity investor

**Magnitude**: capital_in ($)

**Routing**: Projects using tax equity structures

---

### Component: TAX_CREDITS
**Type**: Core

**Addresses**: ITC/PTC qualification—technology eligibility, prevailing wage, domestic content, energy community, and timing.

**Representative risks**: Project doesn't qualify for ITC/PTC; prevailing wage not met; domestic content not achievable; placed-in-service timing at risk.

**Magnitude**: capital_in ($)

---

### Component: BANKABILITY
**Type**: Core

**Addresses**: Legal and contractual readiness for financing—key contract provisions, conditions precedent, force majeure, defaults, assignments, and liability allocation.

**Representative risks**: Conditions precedent outside control; force majeure too broad; default triggers too sensitive; assignment too restrictive; contract terms not bankable.

**Magnitude**: structural

---

### Component: LEGAL_EXPOSURE
**Type**: Core

**Addresses**: Legal and trade risks that affect financing—pending litigation, IP exposure, tariffs, UFLPA compliance, and customs.

**Representative risks**: Litigation pending or threatened; patent infringement exposure; import duties not budgeted; forced labor compliance not documented.

**Counterparty**: Courts, customs, trade authorities

**Magnitude**: capital_cost ($)

---

### Component: CAPITAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within CAPITAL

---

## Topic: CONSTRUCTION

**Scope**: Can we build it on time and on budget?

### Component: EPC_EXECUTION
**Type**: Core

**Addresses**: The EPC workstream—contractor selection and contract, financial stability, experience, budget, schedule, milestones, guarantees, LDs, and change procedures.

**Representative risks**: EPC contractor not selected; contractor lacks experience; budget lacks contingency; schedule not detailed; completion guarantees inadequate.

**Counterparty**: EPC contractor

**Magnitude**: capital_cost ($)

---

### Component: EQUIPMENT_SOLAR
**Type**: Core

**Addresses**: Solar equipment selection—modules, inverters, trackers, manufacturer quality, Tier 1 status, technology maturity, and installation-specific issues.

**Representative risks**: Module manufacturer not Tier 1; technology unproven at scale; bifacial assumptions aggressive; tracker reliability uncertain; rooftop structural assessment incomplete.

**Counterparty**: Module/inverter/tracker suppliers

**Magnitude**: capital_cost ($)

**Routing**: Solar projects

---

### Component: EQUIPMENT_WIND
**Type**: Core

**Addresses**: Wind equipment selection—turbine model, manufacturer quality, availability guarantees, component reliability, and offshore-specific requirements.

**Representative risks**: Turbine model not finalized; manufacturer not top-tier; availability guarantees inadequate; gearbox failure risk; foundation design unproven; Jones Act vessel availability constrained.

**Counterparty**: Turbine supplier

**Magnitude**: capital_cost ($)

**Routing**: Wind projects (land-based and offshore)

---

### Component: EQUIPMENT_STORAGE
**Type**: Core

**Addresses**: Battery equipment selection and safety—chemistry, cell supplier, performance guarantees, thermal management, fire suppression, NFPA 855 compliance, and emergency response.

**Representative risks**: Chemistry unproven; cell supplier not identified; capacity guarantee inadequate; fire suppression not designed; NFPA 855 compliance not confirmed.

**Counterparty**: Battery supplier

**Magnitude**: capital_cost ($)

**Routing**: Storage projects

---

### Component: EQUIPMENT_LFG
**Type**: Core

**Addresses**: LFG equipment selection—gas collection systems, wellfield design, siloxane/H2S treatment, condensate management, and blower/compressor systems.

**Representative risks**: Collection efficiency below design; siloxane treatment not budgeted; H2S exceeds tolerance; condensate management inadequate; blower capacity insufficient.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Routing**: LFG projects

---

### Component: EQUIPMENT_DIGESTER
**Type**: Core

**Addresses**: Anaerobic digester equipment selection—digester vessel design, heating systems, mixing systems, gas handling, and H2S treatment.

**Representative risks**: Digester design doesn't match feedstock; heating capacity insufficient; mixing inadequate; gas storage insufficient; H2S treatment undersized.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Routing**: Anaerobic digester projects

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within CONSTRUCTION

---

## Topic: INTERCONNECTION

**Scope**: Can we connect to the grid (or pipeline)?

### Component: GRID_CONNECTION
**Type**: Core

**Addresses**: Interconnection process and infrastructure—queue position, studies, agreement, substation, protection systems, metering, and upgrades.

**Representative risks**: Queue position not assigned; studies reveal issues; agreement not executed; cost responsibility unclear; substation cost overruns likely.

**Counterparty**: Utility/ISO

**Magnitude**: capital_cost ($)

---

### Component: GRID_COMPLIANCE
**Type**: Core

**Addresses**: Ongoing grid requirements—NERC CIP compliance, grid services, reactive power, settlement, and transmission charges.

**Representative risks**: Cybersecurity requirements not addressed; NERC CIP not planned; grid service requirements unclear; transmission charges underestimated.

**Magnitude**: operating_cost ($/year)

---

### Component: PIPELINE_INJECTION
**Type**: Core

**Addresses**: RNG pipeline interconnection—upgrading to pipeline quality, injection agreement, metering, and credit pathway registration (LCFS, RINs).

**Representative risks**: Upgrading costs underestimated; purity requirements not achievable; injection agreement not secured; LCFS/RIN pathway not confirmed.

**Counterparty**: Pipeline operator

**Magnitude**: revenue ($/year)

**Routing**: RNG projects

---

### Component: COLOCATION_INTEGRATION
**Type**: Core

**Addresses**: Hybrid/co-located project integration—regulatory treatment, interconnection treatment, dispatch optimization, cost allocation, and operating agreements.

**Representative risks**: Interconnection treatment unclear; dispatch optimization unclear; cost allocation disputed; operating agreement not executed.

**Magnitude**: structural

**Routing**: Hybrid/co-located projects

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within INTERCONNECTION

---

## Topic: OPERATIONS

**Scope**: Is the project set up for long-term success?

### Component: OPERATIONS_CONTRACTS
**Type**: Core

**Addresses**: O&M and warranty coverage—provider identification and contract, experience, scope, cost escalation, warranty terms, and claims process.

**Representative risks**: O&M provider not identified; contract not executed; costs exceed benchmarks; warranty terms inadequate; claims process unclear.

**Counterparty**: O&M provider, equipment suppliers

**Magnitude**: operating_cost ($/year)

---

### Component: LIFECYCLE_PLANNING
**Type**: Core

**Addresses**: Long-term financial planning—major maintenance reserves, augmentation strategy, spare parts, decommissioning costs, bonding, and salvage.

**Representative risks**: Major maintenance reserve not planned; augmentation costs not budgeted; decommissioning bond not in place; salvage value overestimated.

**Magnitude**: operating_cost ($/year)

---

### Component: OPERATIONS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within OPERATIONS

---

## Topic: INSURANCE

**Scope**: Is risk adequately transferred?

### Component: INSURANCE
**Type**: Core

**Addresses**: Construction and operations insurance—builder's risk, delay in startup, property, business interruption, liability, and specialty coverage.

**Representative risks**: Builder's risk not in place; DSU coverage inadequate; property insurance not in place; BI coverage inadequate; deductibles too high.

**Counterparty**: Insurers

**Magnitude**: structural

---

### Component: INSURANCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within INSURANCE

---

## Topic: SPONSOR

**Scope**: Can the team execute?

### Component: DEVELOPER_CAPABILITY
**Type**: Core

**Addresses**: Sponsor qualifications—experience, track record, financial stability, key personnel, and capacity.

**Representative risks**: Developer lacks experience with technology; history of failed projects; management unstable; key person risk exists.

**Magnitude**: structural

---

### Component: SPONSOR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within SPONSOR

---

## Topic: COMMUNITY

**Scope**: Will local stakeholders accept the project?

### Component: COMMUNITY_RELATIONS
**Type**: Core

**Addresses**: Local stakeholder relationships—engagement history, organized opposition, political support, media coverage, benefit agreements, and similar project outcomes.

**Representative risks**: No community engagement occurred; organized opposition exists; political opposition exists; negative media coverage; similar projects faced opposition.

**Magnitude**: structural

---

### Component: COMMUNITY_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within COMMUNITY

---

## Topic: PROJECT

**Scope**: Cross-topic integration

### Component: PROJECT_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-topic integration across the project

---

## Summary

| Metric | Count |
|--------|-------|
| Topics | 12 |
| Core Components | 38 |
| Synthesis Components | 12 |
| Total Components | 50 |

## Magnitude Classification

### Magnitude-Relevant

| Category | Components | Unit |
|----------|------------|------|
| revenue | RESOURCE_SOLAR, RESOURCE_WIND, RESOURCE_LFG, RESOURCE_DIGESTER, PPA_CONTRACT, REC_CONTRACT, MERCHANT_EXPOSURE, OFFTAKE_STORAGE, OFFTAKE_COMMUNITY, PIPELINE_INJECTION | $/year |
| capital_in | CONSTRUCTION_DEBT, TERM_DEBT, SPONSOR_EQUITY, TAX_EQUITY, TAX_CREDITS | $ |
| capital_cost | SITE_CHARACTERISTICS, ENVIRONMENTAL_STUDIES, EPC_EXECUTION, EQUIPMENT_SOLAR, EQUIPMENT_WIND, EQUIPMENT_STORAGE, EQUIPMENT_LFG, EQUIPMENT_DIGESTER, GRID_CONNECTION, LEGAL_EXPOSURE | $ |
| operating_cost | LAND_CONTROL, GRID_COMPLIANCE, OPERATIONS_CONTRACTS, LIFECYCLE_PLANNING | $/year |

### Structural

LOCAL_APPROVALS, MAJOR_REVIEWS, OFFTAKER_CREDIT, BANKABILITY, COLOCATION_INTEGRATION, INSURANCE, DEVELOPER_CAPABILITY, COMMUNITY_RELATIONS, all SYNTHESIS components

## Routing

| Component | Applies To |
|-----------|------------|
| RESOURCE_SOLAR | Solar |
| RESOURCE_WIND | Wind |
| RESOURCE_LFG | LFG |
| RESOURCE_DIGESTER | Anaerobic Digester |
| EQUIPMENT_SOLAR | Solar |
| EQUIPMENT_WIND | Wind (land-based and offshore) |
| EQUIPMENT_STORAGE | Storage |
| EQUIPMENT_LFG | LFG |
| EQUIPMENT_DIGESTER | Anaerobic Digester |
| OFFTAKE_STORAGE | Storage |
| OFFTAKE_COMMUNITY | Community Solar |
| REC_CONTRACT | Projects with material environmental credit revenue |
| TAX_EQUITY | Projects using tax equity structures |
| PIPELINE_INJECTION | RNG |
| COLOCATION_INTEGRATION | Hybrid/Co-located |
| All other components | All project types |

