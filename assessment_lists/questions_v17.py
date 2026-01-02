"""
Assessment Questions v17

Changes from v16:
- Removed: OFFTAKER_CREDIT (standalone component)
- Embedded: Credit questions into PPA_CONTRACT, REC_CONTRACT, OFFTAKE_STORAGE
- Rationale: Per criterion #15, risks that assess quality of another component's
  artifacts should be embedded. Aligns with treatment of all other counterparties.
"""

from enum import Enum
from typing import Dict, List


class Topic(Enum):
    SITE = "SITE"
    PERMITTING = "PERMITTING"
    RESOURCE = "RESOURCE"
    OFFTAKE = "OFFTAKE"
    CAPITAL = "CAPITAL"
    CONSTRUCTION = "CONSTRUCTION"
    INTERCONNECTION = "INTERCONNECTION"
    OPERATIONS = "OPERATIONS"
    INSURANCE = "INSURANCE"
    SPONSOR = "SPONSOR"
    COMMUNITY = "COMMUNITY"
    PROJECT = "PROJECT"


class Component(Enum):
    # SITE
    LAND_CONTROL = "LAND_CONTROL"
    SITE_CHARACTERISTICS = "SITE_CHARACTERISTICS"
    ENVIRONMENTAL_STUDIES = "ENVIRONMENTAL_STUDIES"
    SITE_SYNTHESIS = "SITE_SYNTHESIS"
    # PERMITTING
    LOCAL_APPROVALS = "LOCAL_APPROVALS"
    UTILITY_APPROVALS = "UTILITY_APPROVALS"
    PERMITS_SOLAR = "PERMITS_SOLAR"
    PERMITS_WIND = "PERMITS_WIND"
    PERMITS_BIOENERGY = "PERMITS_BIOENERGY"
    PERMITS_STORAGE = "PERMITS_STORAGE"
    PERMITTING_SYNTHESIS = "PERMITTING_SYNTHESIS"
    # RESOURCE
    RESOURCE_SOLAR = "RESOURCE_SOLAR"
    RESOURCE_WIND = "RESOURCE_WIND"
    RESOURCE_LFG = "RESOURCE_LFG"
    RESOURCE_DIGESTER = "RESOURCE_DIGESTER"
    RESOURCE_SYNTHESIS = "RESOURCE_SYNTHESIS"
    # OFFTAKE
    PPA_CONTRACT = "PPA_CONTRACT"
    REC_CONTRACT = "REC_CONTRACT"
    MERCHANT_EXPOSURE = "MERCHANT_EXPOSURE"
    # OFFTAKER_CREDIT removed in v17 - credit embedded in each revenue component
    OFFTAKE_STORAGE = "OFFTAKE_STORAGE"
    OFFTAKE_COMMUNITY = "OFFTAKE_COMMUNITY"
    OFFTAKE_SYNTHESIS = "OFFTAKE_SYNTHESIS"
    # CAPITAL
    CONSTRUCTION_DEBT = "CONSTRUCTION_DEBT"
    TERM_DEBT = "TERM_DEBT"
    EQUITY = "EQUITY"
    TAX_EQUITY = "TAX_EQUITY"
    TAX_CREDITS = "TAX_CREDITS"
    CAPITAL_SYNTHESIS = "CAPITAL_SYNTHESIS"
    # CONSTRUCTION
    EPC_EXECUTION = "EPC_EXECUTION"
    EQUIPMENT_SOLAR = "EQUIPMENT_SOLAR"
    EQUIPMENT_WIND = "EQUIPMENT_WIND"
    EQUIPMENT_STORAGE = "EQUIPMENT_STORAGE"
    EQUIPMENT_LFG = "EQUIPMENT_LFG"
    EQUIPMENT_DIGESTER = "EQUIPMENT_DIGESTER"
    CONSTRUCTION_SYNTHESIS = "CONSTRUCTION_SYNTHESIS"
    # INTERCONNECTION
    GRID_AGREEMENT = "GRID_AGREEMENT"
    GRID_INFRASTRUCTURE = "GRID_INFRASTRUCTURE"
    PIPELINE_INJECTION = "PIPELINE_INJECTION"
    COLOCATION_INTEGRATION = "COLOCATION_INTEGRATION"
    INTERCONNECTION_SYNTHESIS = "INTERCONNECTION_SYNTHESIS"
    # OPERATIONS
    OPERATIONS = "OPERATIONS"
    OPERATIONS_SYNTHESIS = "OPERATIONS_SYNTHESIS"
    # INSURANCE
    INSURANCE = "INSURANCE"
    INSURANCE_SYNTHESIS = "INSURANCE_SYNTHESIS"
    # SPONSOR
    DEVELOPER_CAPABILITY = "DEVELOPER_CAPABILITY"
    SPONSOR_SYNTHESIS = "SPONSOR_SYNTHESIS"
    # COMMUNITY
    COMMUNITY_RELATIONS = "COMMUNITY_RELATIONS"
    COMMUNITY_SYNTHESIS = "COMMUNITY_SYNTHESIS"
    # PROJECT
    PROJECT_SYNTHESIS = "PROJECT_SYNTHESIS"


COMPONENT_TO_TOPIC: Dict[Component, Topic] = {
    Component.LAND_CONTROL: Topic.SITE,
    Component.SITE_CHARACTERISTICS: Topic.SITE,
    Component.ENVIRONMENTAL_STUDIES: Topic.SITE,
    Component.SITE_SYNTHESIS: Topic.SITE,
    Component.LOCAL_APPROVALS: Topic.PERMITTING,
    Component.UTILITY_APPROVALS: Topic.PERMITTING,
    Component.PERMITS_SOLAR: Topic.PERMITTING,
    Component.PERMITS_WIND: Topic.PERMITTING,
    Component.PERMITS_BIOENERGY: Topic.PERMITTING,
    Component.PERMITS_STORAGE: Topic.PERMITTING,
    Component.PERMITTING_SYNTHESIS: Topic.PERMITTING,
    Component.RESOURCE_SOLAR: Topic.RESOURCE,
    Component.RESOURCE_WIND: Topic.RESOURCE,
    Component.RESOURCE_LFG: Topic.RESOURCE,
    Component.RESOURCE_DIGESTER: Topic.RESOURCE,
    Component.RESOURCE_SYNTHESIS: Topic.RESOURCE,
    Component.PPA_CONTRACT: Topic.OFFTAKE,
    Component.REC_CONTRACT: Topic.OFFTAKE,
    Component.MERCHANT_EXPOSURE: Topic.OFFTAKE,
    # OFFTAKER_CREDIT removed in v17
    Component.OFFTAKE_STORAGE: Topic.OFFTAKE,
    Component.OFFTAKE_COMMUNITY: Topic.OFFTAKE,
    Component.OFFTAKE_SYNTHESIS: Topic.OFFTAKE,
    Component.CONSTRUCTION_DEBT: Topic.CAPITAL,
    Component.TERM_DEBT: Topic.CAPITAL,
    Component.EQUITY: Topic.CAPITAL,
    Component.TAX_EQUITY: Topic.CAPITAL,
    Component.TAX_CREDITS: Topic.CAPITAL,
    Component.CAPITAL_SYNTHESIS: Topic.CAPITAL,
    Component.EPC_EXECUTION: Topic.CONSTRUCTION,
    Component.EQUIPMENT_SOLAR: Topic.CONSTRUCTION,
    Component.EQUIPMENT_WIND: Topic.CONSTRUCTION,
    Component.EQUIPMENT_STORAGE: Topic.CONSTRUCTION,
    Component.EQUIPMENT_LFG: Topic.CONSTRUCTION,
    Component.EQUIPMENT_DIGESTER: Topic.CONSTRUCTION,
    Component.CONSTRUCTION_SYNTHESIS: Topic.CONSTRUCTION,
    Component.GRID_AGREEMENT: Topic.INTERCONNECTION,
    Component.GRID_INFRASTRUCTURE: Topic.INTERCONNECTION,
    Component.PIPELINE_INJECTION: Topic.INTERCONNECTION,
    Component.COLOCATION_INTEGRATION: Topic.INTERCONNECTION,
    Component.INTERCONNECTION_SYNTHESIS: Topic.INTERCONNECTION,
    Component.OPERATIONS: Topic.OPERATIONS,
    Component.OPERATIONS_SYNTHESIS: Topic.OPERATIONS,
    Component.INSURANCE: Topic.INSURANCE,
    Component.INSURANCE_SYNTHESIS: Topic.INSURANCE,
    Component.DEVELOPER_CAPABILITY: Topic.SPONSOR,
    Component.SPONSOR_SYNTHESIS: Topic.SPONSOR,
    Component.COMMUNITY_RELATIONS: Topic.COMMUNITY,
    Component.COMMUNITY_SYNTHESIS: Topic.COMMUNITY,
    Component.PROJECT_SYNTHESIS: Topic.PROJECT,
}


COMPONENT_QUESTIONS: Dict[Component, List[str]] = {
    
    # =========================================================================
    # TOPIC: SITE
    # =========================================================================
    
    Component.LAND_CONTROL: [
        "Has a site control agreement been executed or is exclusivity documented?",
        "Does site control extend through the projected operating period?",
        "Are landowner termination rights limited to defined cause events?",
        "Has a title report been obtained showing no material encumbrances?",
        "Are mineral rights addressed or confirmed not to create project risk?",
        "Are decommissioning obligations defined in the site agreement?",
    ],
    
    Component.SITE_CHARACTERISTICS: [
        "Has a preliminary site layout been developed?",
        "Have topographic and boundary surveys been completed?",
        "Have geotechnical studies been completed for foundation design?",
        "Are access roads and easements documented and assessed for project needs?",
        "Is the site outside FEMA flood zones, or are flood risks mitigated?",
        "Do setbacks and height limits allow the planned project capacity?",
    ],
    
    Component.ENVIRONMENTAL_STUDIES: [
        "Has a Phase I Environmental Site Assessment been completed?",
        "If Phase I identified RECs, has a Phase II investigation been completed or confirmed not required?",
        "Are any required remediation costs estimated and budgeted?",
        "Is environmental liability allocation defined in site agreements?",
        "Has a desktop review of protected species and habitats been completed?",
        "Have required biological surveys been completed or confirmed not required?",
        "Have required cultural/archaeological surveys been completed or confirmed not required?",
        "Has tribal consultation been initiated or confirmed not required?",
        "Is there a clear path to compliance for any identified species issues?",
        "Are wetland boundaries delineated and avoidance or mitigation planned, or wetlands confirmed absent?",
        "Have potential mitigation requirements been identified?",
        "Are mitigation measures defined or confirmed not required?",
        "Are mitigation costs estimated and included in the project budget?",
    ],
    
    Component.SITE_SYNTHESIS: [
        "Is the site package complete for financing due diligence?",
        "Are site issues resolved or have clear resolution paths?",
    ],
    
    # =========================================================================
    # TOPIC: PERMITTING
    # =========================================================================
    
    Component.LOCAL_APPROVALS: [
        "Is the site appropriately zoned, or is a zoning change pathway identified?",
        "Has a pre-application meeting with the planning authority occurred?",
        "Has a conditional use permit or equivalent been approved, or confirmed not required?",
        "Have building permits been approved or is the application submitted?",
        "Is a grading/civil permit obtained, or confirmed not required?",
        "Is a stormwater construction permit obtained, or confirmed not required?",
        "Is a permanent stormwater management plan approved, or confirmed not required?",
        "Has the appeal period expired or are appeals resolved?",
    ],
    
    Component.UTILITY_APPROVALS: [
        "Has the applicable environmental review pathway been identified (NEPA/CEQA/state)?",
        "Has the required environmental review been completed or is completion timeline clear?",
        "Have federal land permits been obtained, or confirmed not required?",
        "Is a Certificate of Public Convenience and Necessity (CPCN) obtained, or confirmed not required?",
        "Is FERC approval obtained, or confirmed not required?",
        "Is state utility commission approval obtained, or confirmed not required?",
    ],
    
    Component.PERMITS_SOLAR: [
        "Is an electrical permit obtained or application submitted?",
        "Are any FAA determinations obtained, or confirmed not required?",
    ],
    
    Component.PERMITS_WIND: [
        "Have FAA determinations of no hazard been obtained?",
        "Are noise permits or variances obtained, or confirmed not required?",
        "Is an electrical permit obtained or application submitted?",
        "Is an aviation lighting waiver obtained, or confirmed not required?",
    ],
    
    Component.PERMITS_BIOENERGY: [
        "Is a Clean Air Act permit (Title V or minor source) obtained, or confirmed not required?",
        "Is an NPDES wastewater discharge permit obtained, or confirmed not required?",
        "Is a 401 water quality certification obtained, or confirmed not required?",
        "Is a non-hazardous solid waste permit obtained, or confirmed not required?",
        "Is a hazardous waste permit obtained, or confirmed not required?",
        "Is an electrical permit obtained or application submitted?",
    ],
    
    Component.PERMITS_STORAGE: [
        "Is a fire department permit obtained or application submitted?",
        "Is a hazardous materials permit obtained, or confirmed not required?",
        "Is an electrical permit obtained or application submitted?",
    ],
    
    Component.PERMITTING_SYNTHESIS: [
        "Is the full entitlement pathway clear with realistic timelines?",
        "Are permit conditions collectively achievable within budget and schedule?",
    ],
    
    # =========================================================================
    # TOPIC: RESOURCE
    # =========================================================================
    
    Component.RESOURCE_SOLAR: [
        "Has a solar resource assessment been completed for the site?",
        "Is the resource assessment site-specific (not regional estimates)?",
        "Has an independent engineer reviewed the production estimate?",
        "Are shading losses analyzed and incorporated?",
        "Are DC/AC ratio and clipping losses documented in the production model?",
        "Are degradation assumptions within industry norms?",
        "Are P50 and P90 production estimates documented?",
    ],
    
    Component.RESOURCE_WIND: [
        "Has a wind resource assessment been completed for the site?",
        "Is at least 12 months of on-site met tower data available?",
        "Has an independent engineer reviewed the production estimate?",
        "Are wake losses modeled and documented?",
        "Are turbulence and wind shear characterized in the resource assessment?",
        "Are icing and extreme wind events assessed, or confirmed not applicable?",
        "Are P50 and P90 production estimates documented?",
    ],
    
    Component.RESOURCE_LFG: [
        "Has a landfill gas resource assessment been completed?",
        "Is historical LFG production data available?",
        "Are decline curve projections documented?",
        "Is methane content documented and stable?",
        "Is collection efficiency estimated and documented?",
        "Are gas rights secured with the landfill operator?",
    ],
    
    Component.RESOURCE_DIGESTER: [
        "Has feedstock supply been characterized?",
        "Are feedstock supply agreements executed or in advanced negotiation?",
        "Is feedstock quality and quantity variability understood?",
        "Are backup feedstock sources identified?",
        "Is methane yield estimated and documented?",
        "Is feedstock availability stable through the project life?",
    ],
    
    Component.RESOURCE_SYNTHESIS: [
        "Is the production estimate consistent with resource data and design assumptions?",
        "Has an independent party validated the resource-to-production methodology?",
    ],
    
    # =========================================================================
    # TOPIC: OFFTAKE
    # =========================================================================
    
    Component.PPA_CONTRACT: [
        # Contract identification and execution
        "Has a power offtaker been identified?",
        "Is a PPA term sheet signed?",
        "Is the PPA executed?",
        # Contract terms
        "Does the PPA term extend beyond the debt amortization period?",
        "Are curtailment provisions acceptable (compensated or capped)?",
        "Are termination provisions limited to defined cause events?",
        "Does the PPA permit assignment to lenders or their designees?",
        "Have PPA default provisions been reviewed by lenders or counsel?",
        # Offtaker credit (embedded from v16 OFFTAKER_CREDIT)
        "Is the PPA offtaker investment grade, or is credit enhancement in place?",
        "Are parent guarantees or collateral obtained for the PPA, or confirmed not required?",
    ],
    
    Component.REC_CONTRACT: [
        # Contract identification and execution
        "Has a REC buyer been identified?",
        "Is a REC term sheet signed?",
        "Is the REC contract executed?",
        # Contract terms
        "Is the REC contract term aligned with the PPA or project life?",
        "Are vintage and delivery requirements defined and incorporated into project plans?",
        # Buyer credit (embedded from v16 OFFTAKER_CREDIT)
        "Is the REC buyer investment grade, or is credit support obtained?",
    ],
    
    Component.MERCHANT_EXPOSURE: [
        "Has the merchant revenue share been quantified?",
        "Has merchant exposure been assessed relative to debt service coverage requirements?",
        "Is an independent price forecast available for merchant assumptions?",
        "Is basis risk between the project node and market hub understood?",
        "Are curtailment risks for uncontracted energy quantified?",
    ],
    
    # OFFTAKER_CREDIT removed in v17 - credit questions embedded above
    
    Component.OFFTAKE_STORAGE: [
        # Revenue model
        "Has the storage revenue model been defined (tolling, merchant, capacity)?",
        "Are capacity market revenue streams confirmed, or not part of revenue model?",
        "Are tolling or offtake agreements executed, or not part of revenue model?",
        "Is the revenue stacking strategy validated by market analysis?",
        "Is the dispatch optimization approach defined?",
        "Are grid service requirements defined and incorporated into equipment specifications?",
        # Counterparty credit (embedded from v16 OFFTAKER_CREDIT)
        "Is the tolling counterparty investment grade or is credit support obtained, or not a tolling structure?",
    ],
    
    Component.OFFTAKE_COMMUNITY: [
        "Has a subscriber acquisition strategy been defined?",
        "Is a subscriber management provider contracted?",
        "Are subscriber churn assumptions supported by market data?",
        "Are low-income participation requirements defined and incorporated into the subscriber strategy?",
        "Is the project compliant with program rules?",
        # Note: Subscriber credit risk is implicitly captured in churn assumptions
    ],
    
    Component.OFFTAKE_SYNTHESIS: [
        "Do contracted revenues plus merchant exposure meet debt coverage requirements?",
        "Is the revenue profile stable enough for project financing?",
    ],
    
    # =========================================================================
    # TOPIC: CAPITAL
    # =========================================================================
    
    Component.CONSTRUCTION_DEBT: [
        "Has a construction lender been identified?",
        "Is a construction loan term sheet signed?",
        "Is the construction loan committed?",
        "Does the construction loan amount cover project costs plus contingency?",
        "Does construction loan maturity cover build period plus buffer?",
        "Are drawdown conditions defined and within project control?",
        "Is construction interest capitalized or funded?",
        "Is conversion to permanent financing defined?",
        "Are construction loan conditions precedent defined and within project control?",
    ],
    
    Component.TERM_DEBT: [
        "Has a term lender been identified (or same as construction)?",
        "Is a term loan term sheet signed?",
        "Is the term loan committed (or conversion terms defined)?",
        "Does the term loan amount cover project financing needs?",
        "Is the DSCR coverage ratio within lender requirements?",
        "Are debt covenants defined and projected to be met?",
        "Are debt service reserves sized per lender requirements?",
        "Is the loan maturity aligned with PPA tenor?",
        "Are balloon payment refinancing risks assessed and documented?",
        "Are term loan conditions precedent defined and within project control?",
    ],
    
    Component.EQUITY: [
        "Has the equity investor group been identified (sponsor and/or third-party)?",
        "Are equity commitments documented?",
        "Are equity commitments binding and unconditional?",
        "Is the funding timeline aligned with construction draws?",
        "Are equity conditions precedent defined and within project control?",
        "Are co-investor roles and responsibilities clear, or is there a single equity source?",
    ],
    
    Component.TAX_EQUITY: [
        "Has a tax equity investor been identified?",
        "Is a tax equity term sheet signed?",
        "Is tax equity committed?",
        "Is the tax equity structure finalized (partnership flip, sale-leaseback, inverted lease)?",
        "Are allocation provisions clearly defined?",
        "Are IRS safe harbor requirements satisfied?",
        "Is the funding timeline aligned with placed-in-service?",
    ],
    
    Component.TAX_CREDITS: [
        "Has ITC/PTC eligibility been confirmed for the technology?",
        "Has a tax advisor provided an opinion on credit qualification?",
        "Are prevailing wage requirements being met, or bonus credits not sought?",
        "Is domestic content documented, or bonus credits not sought?",
        "Is energy community status confirmed, or bonus credits not sought?",
        "Is placed-in-service timing aligned with construction schedule?",
    ],
    
    Component.CAPITAL_SYNTHESIS: [
        "Do committed capital sources cover total project costs?",
        "Are funding timelines aligned across debt and equity sources?",
        "Does construction debt convert cleanly to term debt?",
        "Is there adequate downside resilience in the capital structure?",
        "Are force majeure provisions consistent across key contracts?",
        "Are liability caps and indemnities defined across key contracts?",
    ],
    
    # =========================================================================
    # TOPIC: CONSTRUCTION
    # =========================================================================
    
    Component.EPC_EXECUTION: [
        "Has an EPC contractor been identified?",
        "Is the EPC contractor under contract?",
        "Is the construction budget finalized?",
        "Is the construction schedule finalized with critical path identified?",
        "Does the contractor have relevant experience and track record?",
        "Is the contractor financially stable (bonding capacity, balance sheet)?",
        "Does the budget include contingency?",
        "Are completion guarantees and delay LDs included in the EPC contract?",
        "Is the schedule aligned with COD requirements?",
        "Does the EPC contract permit assignment to lenders?",
        "Are EPC liability caps defined in the contract?",
    ],
    
    Component.EQUIPMENT_SOLAR: [
        "Have module suppliers been identified?",
        "Have inverter suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Are delivery timelines confirmed and aligned with construction?",
        "Are modules from Tier 1 manufacturers?",
        "Is the module technology bankable (proven at scale)?",
        "Are inverter suppliers reputable with documented warranty terms?",
        "Is tracker technology proven, or fixed-tilt design used?",
        "Are equipment costs locked or hedged?",
        "Are import duties budgeted for equipment?",
        "Is UFLPA/forced labor compliance documented for the supply chain?",
    ],
    
    Component.EQUIPMENT_WIND: [
        "Has a turbine model been selected?",
        "Has a turbine supplier been identified?",
        "Is a turbine supply agreement executed?",
        "Are delivery timelines confirmed?",
        "Is the turbine model bankable (proven reliability)?",
        "Is the manufacturer financially stable and reputable?",
        "Are availability guarantees included in the supply agreement?",
        "Is gearbox/drivetrain reliability documented by the manufacturer?",
        "Is foundation design proven for site conditions, or is this an onshore project?",
        "Are installation vessels available and contracted, or is this an onshore project?",
        "Are marine surveys completed, or is this an onshore project?",
        "Are import duties budgeted for equipment?",
        "Is UFLPA/forced labor compliance documented for the supply chain?",
    ],
    
    Component.EQUIPMENT_STORAGE: [
        "Has battery chemistry been selected?",
        "Has a battery supplier been identified?",
        "Is a battery supply agreement executed?",
        "Is the battery chemistry bankable (proven at scale)?",
        "Is the cell supplier reputable?",
        "Are capacity and efficiency guarantees included in the supply agreement?",
        "Is thermal management system designed?",
        "Is fire suppression system designed and code-compliant?",
        "Is NFPA 855 compliance confirmed?",
        "Are import duties budgeted for equipment?",
        "Is UFLPA/forced labor compliance documented for the supply chain?",
    ],
    
    Component.EQUIPMENT_LFG: [
        "Has gas collection system been designed?",
        "Have equipment suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Is wellfield design completed for the landfill?",
        "Is siloxane treatment capacity specified?",
        "Is H2S treatment capacity specified?",
        "Is condensate management addressed?",
        "Are blower/compressor systems sized and specified?",
    ],
    
    Component.EQUIPMENT_DIGESTER: [
        "Has digester vessel design been completed?",
        "Have equipment suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Is digester design matched to feedstock characteristics?",
        "Is heating system capacity specified?",
        "Is mixing system specified for the feedstock?",
        "Is H2S treatment capacity specified?",
        "Is biogas storage capacity specified?",
    ],
    
    Component.CONSTRUCTION_SYNTHESIS: [
        "Are EPC contract and equipment procurement aligned for successful delivery?",
        "Is the construction plan achievable within budget and schedule?",
    ],
    
    # =========================================================================
    # TOPIC: INTERCONNECTION
    # =========================================================================
    
    Component.GRID_AGREEMENT: [
        "Has an interconnection application been submitted?",
        "Is queue position assigned?",
        "Has the system impact study been completed?",
        "Has the facilities study been completed?",
        "Is the interconnection agreement executed?",
        "Are cost responsibility provisions defined in the interconnection agreement?",
        "Does the interconnection agreement permit assignment to lenders?",
        "Have ongoing grid compliance requirements been identified?",
        "Is NERC CIP compliance planned, or confirmed not applicable?",
        "Are grid service requirements defined and incorporated into equipment specifications?",
        "Are transmission charges estimated and budgeted?",
    ],
    
    Component.GRID_INFRASTRUCTURE: [
        "Are network upgrade costs defined and budgeted?",
        "Is substation design completed or in progress?",
        "Is substation land secured, or utility-owned substation used?",
        "Is the interconnection infrastructure timeline aligned with COD target?",
        "Are infrastructure contractors identified, or is procurement approach defined?",
    ],
    
    Component.PIPELINE_INJECTION: [
        "Has a pipeline injection point been identified?",
        "Is a pipeline injection agreement executed or in negotiation?",
        "Are gas upgrading costs budgeted to meet pipeline quality specs?",
        "Is LCFS pathway registration complete, or not applicable?",
        "Is RIN pathway confirmed, or not applicable?",
        "Are metering and quality monitoring requirements defined?",
    ],
    
    Component.COLOCATION_INTEGRATION: [
        "Has regulatory treatment of the hybrid configuration been determined?",
        "Is interconnection treatment for the hybrid confirmed?",
        "Is dispatch optimization strategy defined?",
        "Is cost allocation between co-located assets clear?",
        "Are operating agreements between co-located assets executed or in negotiation?",
    ],
    
    Component.INTERCONNECTION_SYNTHESIS: [
        "Is the full interconnection pathway achievable on time and budget?",
        "Are grid/pipeline connection risks adequately mitigated?",
    ],
    
    # =========================================================================
    # TOPIC: OPERATIONS
    # =========================================================================
    
    Component.OPERATIONS: [
        "Has an O&M provider been identified?",
        "Is the O&M contract executed?",
        "Does the O&M provider have relevant experience?",
        "Are O&M costs within industry benchmarks?",
        "Are cost escalation provisions defined in the O&M contract?",
        "Are equipment warranty terms documented?",
        "Is the warranty claims process clear?",
        "Have major maintenance requirements been identified?",
        "Is a major maintenance reserve account planned?",
        "Are battery augmentation costs budgeted, or not a storage project?",
        "Are spare parts provisions defined?",
        "Is a decommissioning cost estimate completed?",
        "Is decommissioning bonding in place or planned?",
        "Are salvage value assumptions documented and justified?",
    ],
    
    Component.OPERATIONS_SYNTHESIS: [
        "Is the project set up for successful long-term operations?",
        "Are lifecycle costs adequately funded?",
    ],
    
    # =========================================================================
    # TOPIC: INSURANCE
    # =========================================================================
    
    Component.INSURANCE: [
        "Is builder's risk insurance in place or committed?",
        "Is delay in startup (DSU) coverage in place?",
        "Is property insurance in place or committed?",
        "Is business interruption coverage in place?",
        "Are deductibles defined and within lender requirements?",
        "Does coverage meet lender requirements?",
        "Have coverage exclusions been reviewed?",
        "Is the insurance program from reputable carriers?",
    ],
    
    Component.INSURANCE_SYNTHESIS: [
        "Does the insurance program adequately cover project risks?",
        "Is the insurance program acceptable to lenders?",
    ],
    
    # =========================================================================
    # TOPIC: SPONSOR
    # =========================================================================
    
    Component.DEVELOPER_CAPABILITY: [
        "Does the developer have experience with this technology type?",
        "Does the developer have a track record of successfully financed projects?",
        "Is the development team stable (no recent key departures)?",
        "Is the sponsor financially stable?",
        "Does the sponsor have capacity to manage this project alongside others?",
        "Is key person risk identified and addressed?",
    ],
    
    Component.SPONSOR_SYNTHESIS: [
        "Is the development team capable of executing this project?",
        "Does the sponsor have adequate resources for this project?",
    ],
    
    # =========================================================================
    # TOPIC: COMMUNITY
    # =========================================================================
    
    Component.COMMUNITY_RELATIONS: [
        "Has community engagement been conducted?",
        "Is organized community opposition absent, or is a response strategy documented?",
        "Is political opposition absent, or is a response strategy documented?",
        "Are community benefit agreements in place, or confirmed not required?",
        "Have similar projects in the area been successfully developed, or is this a new market?",
        "Is media coverage neutral or positive, or is there no significant coverage?",
    ],
    
    Component.COMMUNITY_SYNTHESIS: [
        "Are community and stakeholder risks manageable?",
        "Is the project acceptable to local stakeholders?",
    ],
    
    # =========================================================================
    # TOPIC: PROJECT
    # =========================================================================
    
    Component.PROJECT_SYNTHESIS: [
        "Does the project have a clear path to successful financing?",
        "Are cross-topic dependencies resolved?",
        "Is the overall risk profile acceptable for the target investor base?",
        "Are fatal flaws and blocking issues absent?",
        "Is the project free of pending or threatened litigation?",
        "Is patent/IP infringement risk assessed?",
    ],
}


def get_question_counts():
    """Return question counts."""
    core = sum(len(q) for c, q in COMPONENT_QUESTIONS.items() if not c.value.endswith("_SYNTHESIS"))
    synthesis = sum(len(q) for c, q in COMPONENT_QUESTIONS.items() if c.value.endswith("_SYNTHESIS"))
    return {"core": core, "synthesis": synthesis, "total": core + synthesis}


def validate():
    """Check all components have questions and topic mappings."""
    issues = []
    for comp in Component:
        if comp not in COMPONENT_QUESTIONS or not COMPONENT_QUESTIONS[comp]:
            issues.append(f"Missing questions: {comp.value}")
        if comp not in COMPONENT_TO_TOPIC:
            issues.append(f"Missing topic mapping: {comp.value}")
    return issues


if __name__ == "__main__":
    counts = get_question_counts()
    print(f"Core: {counts['core']}, Synthesis: {counts['synthesis']}, Total: {counts['total']}")
    issues = validate()
    print("✅ Valid" if not issues else f"❌ Issues: {issues}")

