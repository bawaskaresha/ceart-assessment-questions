# Component Taxonomy v14

## Changes from v13

| v13 Component | Action |
|---------------|--------|
| GRID_INTERCONNECTION | Split → **GRID_AGREEMENT** + **GRID_INFRASTRUCTURE** |

**Rationale**: Different counterparties (utility vs. contractors), different lifecycles (IA negotiation vs. substation construction), different expertise to assess (regulatory/commercial vs. engineering).

---

## Topic: SITE

**Scope**: Do we have secure rights to suitable land with understood conditions?

### Component: LAND_CONTROL
**Type**: Core

**Addresses**: Legal control of the project site—lease/purchase agreements, title, liens, encumbrances, mineral rights, and boundaries.

**Counterparty**: Landowner, title company

**Magnitude**: operating_cost ($/year)

---

### Component: SITE_CHARACTERISTICS
**Type**: Core

**Addresses**: Physical attributes and constraints of the site—access, topography, soils, wetlands, flood risk, setbacks, height limits, and buffers.

**Magnitude**: capital_cost ($)

---

### Component: ENVIRONMENTAL_STUDIES
**Type**: Core

**Addresses**: Environmental due diligence—Phase I/II ESA, contamination, brownfield conditions, endangered species surveys, wetland delineation, archaeological surveys, Section 106 review, tribal consultation, and required mitigation measures.

**Magnitude**: capital_cost ($)

---

### Component: SITE_SYNTHESIS
**Type**: Synthesis

---

## Topic: PERMITTING

**Scope**: Do we have the required government approvals?

### Component: LOCAL_APPROVALS
**Type**: Core

**Addresses**: Local government permits—zoning, variances, conditional use permits, site plan approval, building permits, grading permits, and technology-specific local requirements.

**Counterparty**: Local planning authority, building department

**Magnitude**: structural

---

### Component: MAJOR_REVIEWS
**Type**: Core

**Addresses**: Significant government reviews—NEPA, CEQA, state environmental review, federal land permits.

**Counterparty**: Federal/state agencies

**Magnitude**: structural

---

### Component: PERMITTING_SYNTHESIS
**Type**: Synthesis

---

## Topic: RESOURCE

**Scope**: Do we know what the project will produce?

### Component: RESOURCE_SOLAR
**Type**: Core

**Addresses**: Solar resource characterization and production—irradiance data, site-specificity, shading analysis, DC/AC ratio, bifacial assumptions, degradation, and P50/P90 scenarios.

**Magnitude**: revenue ($/year)

**Routing**: Solar projects

---

### Component: RESOURCE_WIND
**Type**: Core

**Addresses**: Wind resource characterization and production—wind speed data, met tower measurements, wake losses, turbulence, wind shear, icing, extreme events, and P50/P90 scenarios.

**Magnitude**: revenue ($/year)

**Routing**: Wind projects

---

### Component: RESOURCE_LFG
**Type**: Core

**Addresses**: Landfill gas resource characterization—LFG production rates, decline curves, methane content, collection efficiency, and gas rights.

**Counterparty**: Landfill operator

**Magnitude**: revenue ($/year)

**Routing**: LFG projects

---

### Component: RESOURCE_DIGESTER
**Type**: Core

**Addresses**: Anaerobic digester resource characterization—feedstock supply agreements, quality and quantity variability, backup sources, and methane yield.

**Counterparty**: Feedstock suppliers

**Magnitude**: revenue ($/year)

**Routing**: Anaerobic digester projects

---

### Component: RESOURCE_SYNTHESIS
**Type**: Synthesis

---

## Topic: OFFTAKE

**Scope**: Who will buy what the project produces?

### Component: PPA_CONTRACT
**Type**: Core

**Addresses**: Power purchase agreement—offtaker identification, negotiation, execution, and key terms (price, term, curtailment, termination, credit support).

**Counterparty**: Power offtaker

**Magnitude**: revenue ($/year)

---

### Component: REC_CONTRACT
**Type**: Core

**Addresses**: Environmental credit contracts—REC buyer identification, negotiation, execution, and key terms (price, term, vintage requirements, delivery obligations).

**Counterparty**: REC buyer

**Magnitude**: revenue ($/year)

**Routing**: Projects with material environmental credit revenue

---

### Component: MERCHANT_EXPOSURE
**Type**: Core

**Addresses**: Uncontracted revenue risk—merchant share relative to debt service, price assumptions, basis risk, and curtailment exposure.

**Magnitude**: revenue ($/year)

---

### Component: OFFTAKER_CREDIT
**Type**: Core

**Addresses**: Creditworthiness of revenue counterparties—offtaker credit, guarantees, collateral, credit enhancement.

**Magnitude**: structural

---

### Component: OFFTAKE_STORAGE
**Type**: Core

**Addresses**: Storage revenue model—revenue stacking, capacity market participation, tolling agreements, dispatch optimization, and grid services.

**Magnitude**: revenue ($/year)

**Routing**: Storage projects

---

### Component: OFFTAKE_COMMUNITY
**Type**: Core

**Addresses**: Community solar subscriber model—acquisition strategy, churn assumptions, program compliance, and low-income requirements.

**Magnitude**: revenue ($/year)

**Routing**: Community solar projects

---

### Component: OFFTAKE_SYNTHESIS
**Type**: Synthesis

---

## Topic: CAPITAL

**Scope**: Where does the money come from, and is the deal bankable?

### Component: CONSTRUCTION_DEBT
**Type**: Core

**Addresses**: Construction-period debt—lender identification, commitment, amount, maturity, interest rate, draws, conditions precedent, and conversion terms.

**Counterparty**: Construction lender

**Magnitude**: capital_in ($)

---

### Component: TERM_DEBT
**Type**: Core

**Addresses**: Permanent/term debt—lender identification, commitment, amount, maturity, amortization, DSCR requirements, covenants, and reserves.

**Counterparty**: Term lender

**Magnitude**: capital_in ($)

---

### Component: EQUITY
**Type**: Core

**Addresses**: Sponsor and third-party equity—investor identification, commitment, amount, funding timeline, and conditions.

**Counterparty**: Sponsor, equity investor

**Magnitude**: capital_in ($)

---

### Component: TAX_EQUITY
**Type**: Core

**Addresses**: Tax equity investment—investor identification, commitment, structure (partnership flip, sale-leaseback, inverted lease), allocation, and conditions precedent.

**Counterparty**: Tax equity investor

**Magnitude**: capital_in ($)

**Routing**: Projects using tax equity structures

---

### Component: TAX_CREDITS
**Type**: Core

**Addresses**: ITC/PTC qualification—technology eligibility, prevailing wage, domestic content, energy community, and timing.

**Magnitude**: capital_in ($)

---

### Component: CAPITAL_SYNTHESIS
**Type**: Synthesis

---

## Topic: CONSTRUCTION

**Scope**: Can we build it on time and on budget?

### Component: EPC_EXECUTION
**Type**: Core

**Addresses**: The EPC workstream—contractor selection and contract, financial stability, experience, budget, schedule, milestones, guarantees, LDs, and change procedures.

**Counterparty**: EPC contractor

**Magnitude**: capital_cost ($)

---

### Component: EQUIPMENT_SOLAR
**Type**: Core

**Addresses**: Solar equipment selection—modules, inverters, trackers, manufacturer quality, Tier 1 status, technology maturity, and installation-specific issues.

**Counterparty**: Module/inverter/tracker suppliers

**Magnitude**: capital_cost ($)

**Routing**: Solar projects

---

### Component: EQUIPMENT_WIND
**Type**: Core

**Addresses**: Wind equipment selection—turbine model, manufacturer quality, availability guarantees, component reliability, and offshore-specific requirements.

**Counterparty**: Turbine supplier

**Magnitude**: capital_cost ($)

**Routing**: Wind projects (land-based and offshore)

---

### Component: EQUIPMENT_STORAGE
**Type**: Core

**Addresses**: Battery equipment selection and safety—chemistry, cell supplier, performance guarantees, thermal management, fire suppression, NFPA 855 compliance, and emergency response.

**Counterparty**: Battery supplier

**Magnitude**: capital_cost ($)

**Routing**: Storage projects

---

### Component: EQUIPMENT_LFG
**Type**: Core

**Addresses**: LFG equipment selection—gas collection systems, wellfield design, siloxane/H2S treatment, condensate management, and blower/compressor systems.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Routing**: LFG projects

---

### Component: EQUIPMENT_DIGESTER
**Type**: Core

**Addresses**: Anaerobic digester equipment selection—digester vessel design, heating systems, mixing systems, gas handling, and H2S treatment.

**Counterparty**: Equipment suppliers

**Magnitude**: capital_cost ($)

**Routing**: Anaerobic digester projects

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

---

## Topic: INTERCONNECTION

**Scope**: Can we connect to the grid (or pipeline)?

### Component: GRID_AGREEMENT
**Type**: Core

**Addresses**: Grid interconnection process and commercial terms—queue position, studies, agreement execution, cost responsibility, assignment rights, NERC CIP compliance, grid service requirements, and transmission charges.

**Counterparty**: Utility/ISO

**Magnitude**: structural

---

### Component: GRID_INFRASTRUCTURE
**Type**: Core

**Addresses**: Grid interconnection physical assets—substation design and construction, protection systems, metering, network upgrades, and timeline alignment with COD.

**Counterparty**: Contractors, utility

**Magnitude**: capital_cost ($)

---

### Component: PIPELINE_INJECTION
**Type**: Core

**Addresses**: RNG pipeline interconnection—upgrading to pipeline quality, injection agreement, metering, and credit pathway registration (LCFS, RINs).

**Counterparty**: Pipeline operator

**Magnitude**: revenue ($/year)

**Routing**: RNG projects

---

### Component: COLOCATION_INTEGRATION
**Type**: Core

**Addresses**: Hybrid/co-located project integration—regulatory treatment, interconnection treatment, dispatch optimization, cost allocation, and operating agreements.

**Magnitude**: structural

**Routing**: Hybrid/co-located projects

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

---

## Topic: OPERATIONS

**Scope**: Is the project set up for long-term success?

### Component: OPERATIONS
**Type**: Core

**Addresses**: Operations readiness—O&M provider identification and contract, experience, scope, cost escalation, warranty terms, claims process, major maintenance reserves, augmentation strategy, spare parts, decommissioning costs, bonding, and salvage.

**Counterparty**: O&M provider, equipment suppliers

**Magnitude**: operating_cost ($/year)

---

### Component: OPERATIONS_SYNTHESIS
**Type**: Synthesis

---

## Topic: INSURANCE

**Scope**: Is risk adequately transferred?

### Component: INSURANCE
**Type**: Core

**Addresses**: Construction and operations insurance—builder's risk, delay in startup, property, business interruption, liability, and specialty coverage.

**Counterparty**: Insurers

**Magnitude**: structural

---

### Component: INSURANCE_SYNTHESIS
**Type**: Synthesis

---

## Topic: SPONSOR

**Scope**: Can the team execute?

### Component: DEVELOPER_CAPABILITY
**Type**: Core

**Addresses**: Sponsor qualifications—experience, track record, financial stability, key personnel, and capacity.

**Magnitude**: structural

---

### Component: SPONSOR_SYNTHESIS
**Type**: Synthesis

---

## Topic: COMMUNITY

**Scope**: Will local stakeholders accept the project?

### Component: COMMUNITY_RELATIONS
**Type**: Core

**Addresses**: Local stakeholder relationships—engagement history, organized opposition, political support, media coverage, benefit agreements, and similar project outcomes.

**Magnitude**: structural

---

### Component: COMMUNITY_SYNTHESIS
**Type**: Synthesis

---

## Topic: PROJECT

**Scope**: Cross-topic integration

### Component: PROJECT_SYNTHESIS
**Type**: Synthesis

---

## Summary

| Metric | v13 | v14 | Change |
|--------|-----|-----|--------|
| Topics | 12 | 12 | — |
| Core Components | 35 | 36 | +1 |
| Synthesis Components | 12 | 12 | — |
| Total Components | 47 | 48 | +1 |

