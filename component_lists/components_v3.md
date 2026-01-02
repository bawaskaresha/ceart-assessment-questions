# Candidate Components v3

## Derivation Process

1. Group risks by coherent domain concept (Criterion 4)
2. Validate splits by differing counterparties/failure modes (Criterion 8)
3. Validate granularity (Criteria 5 vs 6)
4. Let topics emerge from recognizable industry categories (Criterion 10)
5. Add synthesis components for integration (Criterion 13)

---

## Topic: SITE

**Scope**: Does the project have secure, suitable, and accessible land for the full project lifecycle?

### Component: SITE_CONTROL
**Type**: Core

**Addresses**: Security of land rights (lease or ownership) through construction and operations, including term, documentation, and counterparty relationship.

**Representative risks**: Lease costs escalate unreasonably; site control doesn't extend through operations; land lease term doesn't cover operating period; landowner has unfavorable termination rights.

**Magnitude**: operating_cost ($/year)

---

### Component: SITE_ACCESS
**Type**: Core

**Addresses**: Physical and legal ability to reach and cross the site, including roads, easements, and rights-of-way.

**Representative risks**: Access roads not in place; easements insufficient; right-of-way width insufficient; utility corridor conflicts.

**Magnitude**: structural

---

### Component: TITLE
**Type**: Core

**Addresses**: Clean ownership and absence of encumbrances, including liens, mineral rights, boundary issues, and title insurance.

**Representative risks**: Title has liens or encumbrances; mineral rights create risk; no title report exists; boundary disputes exist.

**Magnitude**: structural

---

### Component: SITE_CONDITIONS
**Type**: Core

**Addresses**: Physical suitability of the land, including topography, soils, wetlands, flood risk, and geotechnical characteristics.

**Representative risks**: Topography limits usable area; soil conditions problematic; geotechnical studies not completed; flood zone designation creates issues.

**Magnitude**: capital_cost ($)

---

### Component: SITE_RESTRICTIONS
**Type**: Core

**Addresses**: Non-zoning restrictions on land use, including deed restrictions, conservation easements, HOA requirements, and neighbor consents.

**Representative risks**: Conservation easement restricts development; deed restrictions limit use; HOA approval required; neighbor consent required.

**Magnitude**: structural

---

### Component: SITE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within SITE—do control, access, title, conditions, and restrictions form a coherent package?

---

## Topic: ENVIRONMENTAL

**Scope**: Are environmental conditions understood and environmental risks mitigated?

### Component: SITE_CONTAMINATION
**Type**: Core

**Addresses**: Presence and remediation of contamination, including Phase I/II ESA findings and brownfield conditions.

**Representative risks**: Brownfield contamination discovered late; Phase I identified RECs; Phase II investigation needed; contamination requires remediation.

**Magnitude**: capital_cost ($)

---

### Component: BIOLOGICAL_RESOURCES
**Type**: Core

**Addresses**: Presence of protected species and habitats, including surveys, take permits, and mitigation requirements.

**Representative risks**: Endangered species present; bird/bat mortality studies not completed; eagle take permit required; habitat conservation plan required.

**Magnitude**: structural

---

### Component: CULTURAL_RESOURCES
**Type**: Core

**Addresses**: Archaeological, historic, and tribal cultural resources, including surveys, Section 106 review, and tribal consultation.

**Representative risks**: Archaeological surveys not completed; tribal consultation not completed; sacred sites may be affected; Section 106 review not completed.

**Magnitude**: structural

---

### Component: ENVIRONMENTAL_PERMITS
**Type**: Core

**Addresses**: Required environmental permits, including air, water, stormwater, coastal, and spill prevention.

**Representative risks**: Stormwater permits not obtained; air permits required but not obtained; coastal zone permit required; environmental permits challenged.

**Magnitude**: structural

---

### Component: ENVIRONMENTAL_MITIGATION
**Type**: Core

**Addresses**: Required mitigation measures and their costs, including compensatory mitigation, monitoring, and revegetation.

**Representative risks**: Mitigation measures are costly; compensatory mitigation required; mitigation bank credits not available; revegetation requirements costly.

**Magnitude**: capital_cost ($)

---

### Component: ENVIRONMENTAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within ENVIRONMENTAL—are studies complete and permits achievable?

---

## Topic: PERMITTING

**Scope**: Does the project have the required entitlements and approvals?

### Component: ZONING
**Type**: Core

**Addresses**: Land use entitlements, including zoning compliance, variances, conditional use permits, and agricultural restrictions.

**Representative risks**: Site not appropriately zoned; zoning variance required but not approved; conditional use permit required; zoning appealed or challenged.

**Magnitude**: structural

---

### Component: BUILDING_PERMITS
**Type**: Core

**Addresses**: Construction permits, including building, grading, site plan, and subdivision approvals.

**Representative risks**: Building permits not approved; site plan approval required; grading permit required; building permit requirements not identified.

**Magnitude**: structural

---

### Component: PERMIT_TIMELINE
**Type**: Core

**Addresses**: Permit processing risk, including agency delays, public comment, appeals, and onerous conditions.

**Representative risks**: Permit processing times longer than scheduled; agency staffing shortages delay review; permit conditions require design changes; permit appeal period delays approval.

**Magnitude**: structural

---

### Component: REGULATORY_REVIEWS
**Type**: Core

**Addresses**: Major governmental reviews, including NEPA, CEQA, state environmental review, and federal land permits.

**Representative risks**: NEPA review required but not completed; CEQA review required; BLM right-of-way required; tribal land lease required.

**Magnitude**: structural

---

### Component: SETBACKS
**Type**: Core

**Addresses**: Physical and regulatory constraints on site layout, including setbacks, height limits, coverage limits, and screening requirements.

**Representative risks**: Setback from property line insufficient; height restrictions limit equipment selection; buffer requirements reduce usable area; landscaping requirements costly.

**Magnitude**: capital_cost ($)

---

### Component: PERMITTING_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within PERMITTING—is the permitting pathway clear and achievable?

---

## Topic: RESOURCE

**Scope**: Is the energy resource adequately characterized and production estimates reliable?

### Component: RESOURCE_DATA
**Type**: Core

**Addresses**: Quality and completeness of resource assessment data, including site-specificity, independence, and variability analysis.

**Representative risks**: No resource assessment exists; no independent resource assessment; resource assessment not site-specific; seasonal variability underestimated.

**Magnitude**: revenue ($/year)

---

### Component: PRODUCTION_MODEL
**Type**: Core

**Addresses**: Credibility of production estimates, including availability, degradation, curtailment, and P50/P90 scenarios.

**Representative risks**: Availability assumptions not supported; degradation assumptions exceed norms; curtailment not incorporated; P50/P90 not documented.

**Magnitude**: revenue ($/year)

---

### Component: LOSS_ASSUMPTIONS
**Type**: Core

**Addresses**: Technical loss estimates, including electrical losses (cable, transformer, mismatch) and clipping losses.

**Representative risks**: Inverter clipping losses underestimated; cable losses underestimated; transformer losses underestimated; mismatch losses underestimated.

**Magnitude**: revenue ($/year)

---

### Component: RESOURCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within RESOURCE—do resource data and production estimates form a consistent picture?

---

## Topic: REVENUE

**Scope**: Are revenue sources identified, contracted, and creditworthy?

### Component: PPA
**Type**: Core

**Addresses**: Power purchase agreement status and terms, from counterparty identification through execution, including pricing, term, and termination rights.

**Representative risks**: PPA counterparty not identified; no term sheet exists; PPA not signed; PPA has unfavorable termination rights; curtailment not compensated.

**Magnitude**: revenue ($/year)

---

### Component: RECS
**Type**: Core

**Addresses**: Renewable energy certificate contract status and terms, including eligibility, pricing, volumes, and counterparty credit.

**Representative risks**: REC buyer not identified; no term sheet for RECs; REC contract not signed; REC eligibility lost; project doesn't qualify for target market.

**Magnitude**: revenue ($/year)

---

### Component: MERCHANT
**Type**: Core

**Addresses**: Uncontracted revenue exposure, including price assumptions, basis risk, curtailment, and market dynamics.

**Representative risks**: Merchant exposure too large relative to debt service; no independent price forecast; basis risk underestimated; negative pricing not modeled.

**Magnitude**: revenue ($/year)

---

### Component: OFFTAKER_CREDIT
**Type**: Core

**Addresses**: Creditworthiness of revenue counterparties, including credit enhancement, guarantees, and collateral.

**Representative risks**: Offtaker credit enhancement not in place; parent company guarantee not obtained; hedge counterparty has credit risk.

**Magnitude**: structural

---

### Component: REVENUE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within REVENUE—do contracted revenues cover debt service? Is counterparty credit adequate?

---

## Topic: FINANCING

**Scope**: Is the capital structure complete, committed, and appropriately sized?

### Component: CONSTRUCTION_DEBT
**Type**: Core

**Addresses**: Construction financing status, including commitment, amount, maturity, conversion to permanent financing, and draw schedule.

**Representative risks**: Construction loan not committed; construction loan amount insufficient; maturity doesn't cover build plus buffer; conversion to permanent unclear.

**Magnitude**: capital_in ($)

---

### Component: TERM_DEBT
**Type**: Core

**Addresses**: Permanent debt status and terms, including commitment, amount, amortization, covenants, reserves, and lender experience.

**Representative risks**: Lender has not indicated interest; debt term sheet not signed; DSCR below lender requirements; debt service reserve not sized properly.

**Magnitude**: capital_in ($)

---

### Component: EQUITY
**Type**: Core

**Addresses**: Equity investor commitment, including binding commitment, amount, funding timeline, and investor capability.

**Representative risks**: Equity investor has not committed; equity commitment not binding; equity amount insufficient; funding timeline doesn't align.

**Magnitude**: capital_in ($)

---

### Component: TAX_CREDIT_QUALIFICATION
**Type**: Core

**Addresses**: Eligibility for ITC/PTC, including technology qualification, prevailing wage/apprenticeship, domestic content, energy community, and placed-in-service timing.

**Representative risks**: Project doesn't qualify for ITC/PTC; prevailing wage requirements not met; domestic content bonus not achievable; no tax advisor has confirmed.

**Magnitude**: capital_in ($)

---

### Component: TAX_EQUITY_INVESTOR
**Type**: Core

**Addresses**: Tax equity investor relationship, from indication of interest through commitment, including flip structure, investor experience, and conditions precedent.

**Representative risks**: Tax equity investor has not indicated interest; term sheet not signed; commitment letter not signed; flip structure unclear.

**Magnitude**: capital_in ($)

---

### Component: TAX_INCENTIVES
**Type**: Core

**Addresses**: Non-ITC tax benefits, including state incentives, property tax abatement, PILOT agreements, and sales tax exemptions.

**Representative risks**: State tax incentives not confirmed; property tax abatement not secured; PILOT agreement not executed; sales tax exemption not confirmed.

**Magnitude**: capital_in ($)

---

### Component: CAPITAL_STRUCTURE
**Type**: Core

**Addresses**: Overall capital stack adequacy, including sources/uses balance, working capital, cash waterfall, and sensitivity to downside scenarios.

**Representative risks**: Cash waterfall not documented; downside scenarios not modeled; working capital needs underestimated; cash flow timing mismatches exist.

**Magnitude**: structural

---

### Component: HEDGING
**Type**: Core

**Addresses**: Price and currency risk management, including hedge structure, tenor, ratio, counterparty, and mark-to-market exposure.

**Representative risks**: Foreign exchange exposure not hedged; hedge tenor doesn't match debt term; basis swap not properly structured; hedge termination triggers exist.

**Magnitude**: structural

---

### Component: FINANCING_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within FINANCING—does the capital stack close without gaps? Are funding timelines aligned?

---

## Topic: CONSTRUCTION

**Scope**: Is the project constructable on budget and on schedule?

### Component: EPC_CONTRACTOR
**Type**: Core

**Addresses**: EPC contractor status, from selection through contract, including financial stability, experience, bonding, and change order procedures.

**Representative risks**: EPC contractor not selected; contractor not under contract; contractor not financially stable; contractor lacks experience with technology.

**Magnitude**: capital_cost ($)

---

### Component: SCHEDULE
**Type**: Core

**Addresses**: Construction timeline credibility, including critical path, weather contingency, alignment with permits and interconnection, and COD achievability.

**Representative risks**: Schedule not detailed; critical path not identified; schedule doesn't align with interconnection timelines; commissioning timeline unrealistic.

**Magnitude**: structural

---

### Component: BUDGET
**Type**: Core

**Addresses**: Construction cost estimates, including contingency, alignment with EPC contract, soft costs, and temporary facilities.

**Representative risks**: Cost estimates preliminary only; budget doesn't include adequate contingency; soft costs underestimated; budget doesn't align with EPC contract.

**Magnitude**: capital_cost ($)

---

### Component: EQUIPMENT_PROCUREMENT
**Type**: Core

**Addresses**: Equipment sourcing, including supplier identification, delivery timeline, cost lock-in, and supply chain risks.

**Representative risks**: Equipment suppliers not identified; long-lead equipment not secured; equipment costs not locked in; supply chain disruptions not planned for.

**Magnitude**: capital_cost ($)

---

### Component: ENGINEERING
**Type**: Core

**Addresses**: Design completeness and quality, including feasibility study, detailed engineering, independent engineer review, and documentation.

**Representative risks**: Engineering designs incomplete; feasibility study not completed; designs not reviewed by IE; as-built documentation not required.

**Magnitude**: structural

---

### Component: CONSTRUCTION_LOGISTICS
**Type**: Core

**Addresses**: Physical construction logistics, including transport permits, road use agreements, laydown areas, and temporary easements.

**Representative risks**: Oversize transport permits not secured; road use agreements not in place; laydown area not secured; bridge weight limits affect delivery.

**Magnitude**: structural

---

### Component: COMPLETION_GUARANTEES
**Type**: Core

**Addresses**: Risk allocation for completion, including performance standards, testing criteria, delay LDs, defects liability, and cost overrun commitments.

**Representative risks**: Completion guarantees not included; performance standards not defined; delay LDs insufficient; defects liability period too short.

**Magnitude**: structural

---

### Component: LABOR
**Type**: Core

**Addresses**: Workforce availability and capability, including labor market, training, post-completion support, and punch list resolution.

**Representative risks**: Labor shortage exists in region; training for operations staff not included; punch list resolution timeline unrealistic; warranty callback costs not budgeted.

**Magnitude**: operating_cost ($/year)

---

### Component: CONSTRUCTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within CONSTRUCTION—do schedule, budget, and contractor align? Are completion guarantees adequate?

---

## Topic: INSURANCE

**Scope**: Is risk adequately transferred through insurance?

### Component: CONSTRUCTION_INSURANCE
**Type**: Core

**Addresses**: Insurance during construction, including builder's risk, delay in startup, construction liability, and terrorism coverage.

**Representative risks**: Builder's risk not in place; delay in startup coverage inadequate; builder's risk doesn't cover full replacement cost; construction liability inadequate.

**Magnitude**: structural

---

### Component: OPERATIONS_INSURANCE
**Type**: Core

**Addresses**: Insurance during operations, including property, business interruption, liability, cyber, and weather-related coverage.

**Representative risks**: Property insurance not in place; BI coverage inadequate; deductibles too high; insurance doesn't meet lender requirements.

**Magnitude**: structural

---

### Component: SPECIALTY_INSURANCE
**Type**: Core

**Addresses**: Specialized coverage, including environmental liability, battery fire, professional liability, and revenue protection products.

**Representative risks**: Environmental liability needed but absent; battery fire insurance has exclusions; professional liability not covered; revenue put not in place.

**Magnitude**: structural

---

### Component: INSURANCE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within INSURANCE—does coverage match project risk profile? Are exclusions and deductibles acceptable?

---

## Topic: OPERATIONS

**Scope**: Is the project set up for successful long-term operations?

### Component: OM_CONTRACT
**Type**: Core

**Addresses**: O&M arrangement status and terms, including provider identification, contract execution, scope, costs, and escalation.

**Representative risks**: O&M provider not identified; O&M contract not executed; scope doesn't include major maintenance; O&M costs exceed benchmarks.

**Magnitude**: operating_cost ($/year)

---

### Component: MAINTENANCE_RESERVES
**Type**: Core

**Addresses**: Long-term maintenance funding, including major maintenance reserves, spare parts, augmentation strategy, and operating budget ramp-up.

**Representative risks**: Major maintenance reserve not planned; spare parts availability not addressed; augmentation costs not budgeted; ramp-up revenue shortfall not modeled.

**Magnitude**: operating_cost ($/year)

---

### Component: WARRANTIES
**Type**: Core

**Addresses**: Equipment warranty coverage and process, including warranty terms, claims process, and start date alignment.

**Representative risks**: Warranty terms inadequate; warranty claims process unclear; major equipment warranties inadequate; warranty start date creates gap.

**Magnitude**: structural

---

### Component: DECOMMISSIONING
**Type**: Core

**Addresses**: End-of-life planning, including decommissioning cost estimates, bonding, asset retirement obligations, salvage value, and repowering rights.

**Representative risks**: Decommissioning bond not in place; cost estimates inadequate; salvage value overestimated; repowering rights not secured.

**Magnitude**: capital_cost ($)

---

### Component: OPERATIONS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within OPERATIONS—is operations infrastructure complete? Are lifecycle costs budgeted?

---

## Topic: INTERCONNECTION

**Scope**: Can the project connect to the grid on time and within budget?

### Component: INTERCONNECTION_STUDIES
**Type**: Core

**Addresses**: Grid study status and findings, including queue position, system impact study, facilities study, and network upgrade costs.

**Representative risks**: Queue position not assigned; system impact study not completed; facilities study not completed; interconnection cost estimates not based on completed studies.

**Magnitude**: capital_cost ($)

---

### Component: INTERCONNECTION_AGREEMENT
**Type**: Core

**Addresses**: Interconnection contract status and terms, including execution, cost responsibility, payment milestones, and termination rights.

**Representative risks**: Interconnection agreement not executed; cost responsibility unclear; interconnection costs exceed budget; utility is adversarial.

**Magnitude**: capital_cost ($)

---

### Component: GRID_INFRASTRUCTURE
**Type**: Core

**Addresses**: Physical grid connection, including substation, protection systems, metering, SCADA, and required upgrades.

**Representative risks**: Substation land not secured; protection systems inadequate; metering requirements not specified; substation cost overruns likely.

**Magnitude**: capital_cost ($)

---

### Component: GRID_COMPLIANCE
**Type**: Core

**Addresses**: Grid technical and commercial requirements, including NERC compliance, grid services, settlement, and ongoing charges.

**Representative risks**: Cybersecurity requirements not addressed; NERC CIP compliance not planned; transmission charges underestimated; grid service requirements unclear.

**Magnitude**: operating_cost ($/year)

---

### Component: INTERCONNECTION_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within INTERCONNECTION—is timeline achievable? Are all grid requirements identified and budgeted?

---

## Topic: STAKEHOLDER

**Scope**: Are stakeholder relationships managed and risks mitigated?

### Component: DEVELOPER
**Type**: Core

**Addresses**: Developer capability and stability, including experience, financial stability, key personnel, and track record.

**Representative risks**: Developer lacks experience with technology; management team unstable; key person risk exists; developer has history of failed projects.

**Magnitude**: structural

---

### Component: COMMUNITY
**Type**: Core

**Addresses**: Community and political relationships, including outreach, opposition, support, environmental justice, and benefit agreements.

**Representative risks**: No community engagement has occurred; organized opposition exists; political opposition exists; environmental justice concerns exist.

**Magnitude**: structural

---

### Component: STAKEHOLDER_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within STAKEHOLDER—is community risk manageable? Does developer have capacity to execute?

---

## Topic: LEGAL

**Scope**: Is the legal structure sound and properly documented?

### Component: CONTRACTS
**Type**: Core

**Addresses**: Key contract terms and bankability, including conditions precedent, force majeure, change of control, default provisions, and assignment.

**Representative risks**: Conditions precedent outside project control; force majeure too broad; assignment provisions too restrictive; default triggers too sensitive.

**Magnitude**: structural

---

### Component: LITIGATION
**Type**: Core

**Addresses**: Pending or threatened legal actions, including project-specific litigation, IP issues, and developer disputes.

**Representative risks**: Litigation pending or threatened; technology licensing issues exist; patent infringement exposure exists; developer has history of disputes.

**Magnitude**: structural

---

### Component: TRADE_COMPLIANCE
**Type**: Core

**Addresses**: Import and trade requirements, including tariffs, duties, UFLPA compliance, and country-of-origin documentation.

**Representative risks**: Import duties not budgeted; forced labor compliance not documented; anti-circumvention duties risk exists; customs delays not budgeted.

**Magnitude**: capital_cost ($)

---

### Component: LEGAL_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within LEGAL—are key contracts complete and bankable? Are legal risks mitigated?

---

## Topic: SOLAR

**Scope**: Are solar-specific technical risks addressed?

### Component: SOLAR_MODULES
**Type**: Core

**Addresses**: Module technology and supplier, including manufacturer bankability, technology maturity, performance characteristics, and degradation.

**Representative risks**: Module manufacturer not Tier 1 bankable; module technology unproven at scale; bifacial gain assumptions too aggressive; LID/PID risk not mitigated.

**Magnitude**: revenue ($/year)

---

### Component: SOLAR_BOS
**Type**: Core

**Addresses**: Balance of system design, including trackers, DC/AC ratio, shading, vegetation management, and installation-specific issues (rooftop, floating).

**Representative risks**: Tracker system failures not accounted for; DC/AC ratio too aggressive; shade analysis not completed; rooftop structural assessment not completed.

**Magnitude**: capital_cost ($)

---

### Component: SOLAR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within SOLAR—are solar-specific technical risks adequately addressed?

---

## Topic: WIND

**Scope**: Are wind-specific technical risks addressed?

### Component: WIND_TURBINES
**Type**: Core

**Addresses**: Turbine technology and supplier, including manufacturer stability, availability guarantees, component reliability, and logistics.

**Representative risks**: Turbine model not finalized; manufacturer not top-tier; availability guarantees inadequate; gearbox/bearing failure risk not addressed.

**Magnitude**: capital_cost ($)

---

### Component: WIND_RESOURCE
**Type**: Core

**Addresses**: Wind-specific resource characterization, including wake losses, turbulence, wind shear, icing, and extreme events.

**Representative risks**: Wake losses underestimated; turbulence intensity underestimated; wind shear assumptions incorrect; icing losses not modeled.

**Magnitude**: revenue ($/year)

---

### Component: WIND_SITING
**Type**: Core

**Addresses**: Wind-specific siting constraints, including FAA, radar, noise, shadow flicker, and setbacks from residences.

**Representative risks**: FAA determination not obtained; DOD radar interference concerns; noise studies not completed; shadow flicker studies not completed.

**Magnitude**: structural

---

### Component: OFFSHORE_WIND
**Type**: Core

**Addresses**: Offshore-specific risks, including foundation design, Jones Act vessels, marine surveys, cable burial, and offshore logistics.

**Representative risks**: Offshore foundation design unproven; Jones Act vessel availability constrained; marine mammal surveys not completed; offshore weather windows limited.

**Magnitude**: capital_cost ($)

---

### Component: WIND_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within WIND—are wind-specific technical risks adequately addressed?

---

## Topic: STORAGE

**Scope**: Are battery storage-specific risks addressed?

### Component: BATTERY_SYSTEM
**Type**: Core

**Addresses**: Battery technology and supplier, including chemistry, supplier, performance guarantees, thermal management, and BMS.

**Representative risks**: Battery chemistry unproven; cell supplier not identified; capacity guarantee terms inadequate; round-trip efficiency assumptions too high.

**Magnitude**: capital_cost ($)

---

### Component: BATTERY_SAFETY
**Type**: Core

**Addresses**: Battery safety systems and compliance, including fire suppression, NFPA 855, thermal management, setbacks, and emergency response.

**Representative risks**: Fire suppression not designed; NFPA 855 compliance not confirmed; safety setback requirements not met; emergency response plan required.

**Magnitude**: structural

---

### Component: BATTERY_REVENUE
**Type**: Core

**Addresses**: Storage revenue model, including revenue stacking, capacity market, tolling, dispatch optimization, and grid service requirements.

**Representative risks**: Revenue stacking assumptions unproven; capacity market participation not confirmed; dispatch strategy unclear; grid service guarantees inadequate.

**Magnitude**: revenue ($/year)

---

### Component: STORAGE_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within STORAGE—are storage-specific risks adequately addressed?

---

## Topic: LANDFILL_GAS

**Scope**: Are landfill gas-specific risks addressed?

### Component: LFG_RESOURCE
**Type**: Core

**Addresses**: Landfill gas availability and quality, including production decline, methane content, gas composition, and wellfield expansion.

**Representative risks**: LFG production declining faster than modeled; methane content lower than projected; gas composition variability exceeds tolerance; landfill closure imminent.

**Magnitude**: revenue ($/year)

---

### Component: LFG_INFRASTRUCTURE
**Type**: Core

**Addresses**: Gas collection and treatment systems, including collection efficiency, siloxane/H2S treatment, condensate management, and settlement damage.

**Representative risks**: Collection system efficiency below design; siloxane treatment not budgeted; H2S levels exceed tolerance; landfill settlement may damage infrastructure.

**Magnitude**: capital_cost ($)

---

### Component: LFG_AGREEMENTS
**Type**: Core

**Addresses**: Landfill gas rights and regulatory compliance, including gas rights agreement, landfill operator relationship, EPA compliance, and RIN eligibility.

**Representative risks**: Gas rights agreement not executed; landfill owner relationship contentious; landfill has EPA violations; RIN pathway challenged.

**Magnitude**: revenue ($/year)

---

### Component: LFG_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within LANDFILL_GAS—is resource adequately characterized? Are gas rights secure?

---

## Topic: BIOGAS

**Scope**: Are anaerobic digester/biogas-specific risks addressed?

### Component: AD_FEEDSTOCK
**Type**: Core

**Addresses**: Feedstock supply and economics, including supply agreements, quality variability, pricing, competition, and backup sources.

**Representative risks**: Feedstock supply agreements not secured; feedstock quality highly variable; feedstock pricing volatile; no backup sources identified.

**Magnitude**: revenue ($/year)

---

### Component: AD_DIGESTATE
**Type**: Core

**Addresses**: Digestate management, including offtake agreements, disposal costs, quality issues, nutrient management, and odor control.

**Representative risks**: Digestate offtake not secured; disposal costs underestimated; digestate quality limits markets; nutrient management plan not approved.

**Magnitude**: operating_cost ($/year)

---

### Component: AD_PROCESS
**Type**: Core

**Addresses**: Digester design and operation, including process stability, heating requirements, parasitic load, and biogas handling.

**Representative risks**: Biological process stability uncertain; digester design doesn't match feedstock; heating requirements underestimated; biogas storage insufficient.

**Magnitude**: capital_cost ($)

---

### Component: AD_RNG
**Type**: Core

**Addresses**: Renewable natural gas pathway, including upgrading costs, purity requirements, pipeline injection agreement, and LCFS credits.

**Representative risks**: Biogas upgrading costs underestimated; purity requirements may not be achievable; injection agreement not secured; LCFS pathway not confirmed.

**Magnitude**: revenue ($/year)

---

### Component: BIOGAS_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within BIOGAS—is feedstock secure? Is biogas/RNG pathway viable?

---

## Topic: HYBRID

**Scope**: Are co-located/hybrid project integration risks addressed?

### Component: HYBRID_INTEGRATION
**Type**: Core

**Addresses**: Co-location and hybrid project integration, including regulatory treatment, dispatch optimization, cost allocation, and operating agreements.

**Representative risks**: Interconnection treatment as storage vs generation unclear; co-located charging optimization unclear; common facilities cost allocation unclear; operating agreement not executed.

**Magnitude**: structural

---

### Component: HYBRID_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within HYBRID—are integration issues resolved? Is co-location value captured?

---

## Topic: COMMUNITY_SOLAR

**Scope**: Are community solar-specific risks addressed?

### Component: SUBSCRIBER_MANAGEMENT
**Type**: Core

**Addresses**: Community solar subscriber acquisition and retention, including acquisition strategy, churn modeling, and low-income requirements.

**Representative risks**: Subscriber acquisition not planned; subscriber churn not modeled; low-income carve-out requirements not met.

**Magnitude**: revenue ($/year)

---

### Component: COMMUNITY_SOLAR_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-component integration within COMMUNITY_SOLAR—is subscriber strategy viable?

---

## Topic: PROJECT_SYNTHESIS

### Component: PROJECT_SYNTHESIS
**Type**: Synthesis

**Addresses**: Cross-topic integration across the project—does the project have a clear path to financing? Are cross-cutting risks integrated?

---

## Summary

| Metric | Count |
|--------|-------|
| Topics | 17 |
| Core Components | 55 |
| Synthesis Components | 17 |
| Total Components | 72 |

## Magnitude Classification

### Magnitude-Relevant

| Category | Components | Unit |
|----------|------------|------|
| revenue | RESOURCE_DATA, PRODUCTION_MODEL, LOSS_ASSUMPTIONS, PPA, RECS, MERCHANT, SOLAR_MODULES, WIND_RESOURCE, LFG_RESOURCE, LFG_AGREEMENTS, AD_FEEDSTOCK, AD_RNG, BATTERY_REVENUE, SUBSCRIBER_MANAGEMENT | $/year |
| capital_in | CONSTRUCTION_DEBT, TERM_DEBT, EQUITY, TAX_CREDIT_QUALIFICATION, TAX_EQUITY_INVESTOR, TAX_INCENTIVES | $ |
| capital_cost | SITE_CONDITIONS, SITE_CONTAMINATION, EPC_CONTRACTOR, BUDGET, EQUIPMENT_PROCUREMENT, INTERCONNECTION_STUDIES, INTERCONNECTION_AGREEMENT, GRID_INFRASTRUCTURE, SOLAR_BOS, WIND_TURBINES, OFFSHORE_WIND, BATTERY_SYSTEM, LFG_INFRASTRUCTURE, AD_PROCESS, SETBACKS, ENVIRONMENTAL_MITIGATION, TRADE_COMPLIANCE, DECOMMISSIONING | $ |
| operating_cost | SITE_CONTROL, OM_CONTRACT, MAINTENANCE_RESERVES, GRID_COMPLIANCE, AD_DIGESTATE, LABOR | $/year |

### Structural

SITE_ACCESS, TITLE, SITE_RESTRICTIONS, BIOLOGICAL_RESOURCES, CULTURAL_RESOURCES, ENVIRONMENTAL_PERMITS, ZONING, BUILDING_PERMITS, PERMIT_TIMELINE, REGULATORY_REVIEWS, OFFTAKER_CREDIT, CAPITAL_STRUCTURE, HEDGING, SCHEDULE, ENGINEERING, CONSTRUCTION_LOGISTICS, COMPLETION_GUARANTEES, CONSTRUCTION_INSURANCE, OPERATIONS_INSURANCE, SPECIALTY_INSURANCE, WARRANTIES, DEVELOPER, COMMUNITY, CONTRACTS, LITIGATION, WIND_SITING, BATTERY_SAFETY, HYBRID_INTEGRATION, all SYNTHESIS components

## Routing

| Component | Applies To |
|-----------|------------|
| SOLAR_MODULES, SOLAR_BOS | Solar |
| WIND_TURBINES, WIND_RESOURCE, WIND_SITING | Wind |
| OFFSHORE_WIND | Offshore Wind |
| BATTERY_SYSTEM, BATTERY_SAFETY, BATTERY_REVENUE | Storage |
| LFG_RESOURCE, LFG_INFRASTRUCTURE, LFG_AGREEMENTS | Landfill Gas |
| AD_FEEDSTOCK, AD_DIGESTATE, AD_PROCESS | Biogas/Digester |
| AD_RNG | Biogas/RNG |
| SUBSCRIBER_MANAGEMENT | Community Solar |
| HYBRID_INTEGRATION | Hybrid/Co-located |
| All other components | All project types |



