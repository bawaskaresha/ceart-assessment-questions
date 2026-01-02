"""
Assessment Questions v12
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
    MAJOR_REVIEWS = "MAJOR_REVIEWS"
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
    OFFTAKER_CREDIT = "OFFTAKER_CREDIT"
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
    GRID_CONNECTION = "GRID_CONNECTION"
    GRID_COMPLIANCE = "GRID_COMPLIANCE"
    PIPELINE_INJECTION = "PIPELINE_INJECTION"
    COLOCATION_INTEGRATION = "COLOCATION_INTEGRATION"
    INTERCONNECTION_SYNTHESIS = "INTERCONNECTION_SYNTHESIS"
    # OPERATIONS
    OPERATIONS_CONTRACTS = "OPERATIONS_CONTRACTS"
    LIFECYCLE_PLANNING = "LIFECYCLE_PLANNING"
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
    Component.MAJOR_REVIEWS: Topic.PERMITTING,
    Component.PERMITTING_SYNTHESIS: Topic.PERMITTING,
    Component.RESOURCE_SOLAR: Topic.RESOURCE,
    Component.RESOURCE_WIND: Topic.RESOURCE,
    Component.RESOURCE_LFG: Topic.RESOURCE,
    Component.RESOURCE_DIGESTER: Topic.RESOURCE,
    Component.RESOURCE_SYNTHESIS: Topic.RESOURCE,
    Component.PPA_CONTRACT: Topic.OFFTAKE,
    Component.REC_CONTRACT: Topic.OFFTAKE,
    Component.MERCHANT_EXPOSURE: Topic.OFFTAKE,
    Component.OFFTAKER_CREDIT: Topic.OFFTAKE,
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
    Component.GRID_CONNECTION: Topic.INTERCONNECTION,
    Component.GRID_COMPLIANCE: Topic.INTERCONNECTION,
    Component.PIPELINE_INJECTION: Topic.INTERCONNECTION,
    Component.COLOCATION_INTEGRATION: Topic.INTERCONNECTION,
    Component.INTERCONNECTION_SYNTHESIS: Topic.INTERCONNECTION,
    Component.OPERATIONS_CONTRACTS: Topic.OPERATIONS,
    Component.LIFECYCLE_PLANNING: Topic.OPERATIONS,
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
        "Are decommissioning obligations defined and acceptable?",
    ],
    
    Component.SITE_CHARACTERISTICS: [
        "Has a preliminary site layout been developed?",
        "Have topographic and boundary surveys been completed?",
        "Have geotechnical studies been completed for foundation design?",
        "Are access roads and easements sufficient for construction and operations?",
        "Is the site outside FEMA flood zones, or are flood risks mitigated?",
        "Do setbacks and height limits allow the planned project capacity?",
    ],
    
    Component.ENVIRONMENTAL_STUDIES: [
        "Has a Phase I Environmental Site Assessment been completed?",
        "If Phase I identified RECs, has a Phase II investigation been completed or confirmed not required?",
        "Are any required remediation costs estimated and budgeted?",
        "Is environmental liability appropriately allocated in site agreements?",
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
        "Are permit conditions acceptable and achievable?",
        "Has the appeal period expired or are appeals resolved?",
    ],
    
    Component.MAJOR_REVIEWS: [
        "Has the applicable environmental review pathway been identified (NEPA/CEQA/state), or confirmed not required?",
        "Has the required environmental review been completed or is completion timeline clear?",
        "Have federal land permits been obtained, or confirmed not required?",
        "Are environmental review conditions acceptable and incorporated into project plans?",
        "Is the environmental review legally defensible (no procedural defects)?",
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
        "Are DC/AC ratio and clipping losses appropriately modeled?",
        "Are degradation assumptions within industry norms?",
        "Are P50 and P90 production estimates documented?",
    ],
    
    Component.RESOURCE_WIND: [
        "Has a wind resource assessment been completed for the site?",
        "Is at least 12 months of on-site met tower data available?",
        "Has an independent engineer reviewed the production estimate?",
        "Are wake losses modeled using appropriate tools?",
        "Are turbulence and wind shear appropriately characterized?",
        "Are icing and extreme wind events assessed, or confirmed not applicable?",
        "Are P50 and P90 production estimates documented?",
        "Have FAA determinations been obtained or confirmed not required?",
        "Have noise study requirements been satisfied?",
    ],
    
    Component.RESOURCE_LFG: [
        "Has a landfill gas resource assessment been completed?",
        "Is historical LFG production data available?",
        "Are decline curve projections documented and reasonable?",
        "Is methane content sufficient and stable?",
        "Is collection efficiency appropriately estimated?",
        "Are gas rights secured with the landfill operator?",
    ],
    
    Component.RESOURCE_DIGESTER: [
        "Has feedstock supply been characterized?",
        "Are feedstock supply agreements executed or in advanced negotiation?",
        "Is feedstock quality and quantity variability understood?",
        "Are backup feedstock sources identified?",
        "Is methane yield appropriately estimated?",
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
        "Has a power offtaker been identified?",
        "Is a PPA term sheet signed?",
        "Is the PPA executed?",
        "Is the PPA term sufficient for debt amortization?",
        "Are curtailment provisions acceptable (compensated or capped)?",
        "Are termination provisions limited to defined cause events?",
        # Embedded from BANKABILITY
        "Are PPA assignment rights sufficient for lender security interests?",
        "Are PPA default provisions acceptable to lenders?",
    ],
    
    Component.REC_CONTRACT: [
        "Has a REC buyer been identified?",
        "Is a REC term sheet signed?",
        "Is the REC contract executed?",
        "Is the REC contract term aligned with the PPA or project life?",
        "Are vintage and delivery requirements achievable?",
    ],
    
    Component.MERCHANT_EXPOSURE: [
        "Has the merchant revenue share been quantified?",
        "Is merchant exposure acceptable relative to debt service coverage?",
        "Is an independent price forecast available for merchant assumptions?",
        "Is basis risk between the project node and market hub understood?",
        "Are curtailment risks for uncontracted energy quantified?",
    ],
    
    Component.OFFTAKER_CREDIT: [
        "Has offtaker creditworthiness been assessed?",
        "Is the offtaker investment grade, or is credit enhancement in place?",
        "Are parent guarantees or collateral obtained, or confirmed not required?",
        "Is counterparty credit risk acceptable to lenders?",
    ],
    
    Component.OFFTAKE_STORAGE: [
        "Has the storage revenue model been defined (tolling, merchant, capacity)?",
        "Are capacity market revenue streams confirmed, or not part of revenue model?",
        "Are tolling or offtake agreements executed, or not part of revenue model?",
        "Is the revenue stacking strategy validated by market analysis?",
        "Is the dispatch optimization approach defined?",
        "Are grid service requirements understood and achievable?",
    ],
    
    Component.OFFTAKE_COMMUNITY: [
        "Has a subscriber acquisition strategy been defined?",
        "Is a subscriber management provider contracted?",
        "Are subscriber churn assumptions supported by market data?",
        "Are low-income participation requirements achievable?",
        "Is the project compliant with program rules?",
    ],
    
    Component.OFFTAKE_SYNTHESIS: [
        "Do contracted revenues plus acceptable merchant provide adequate debt coverage?",
        "Is the revenue profile stable enough for project financing?",
    ],
    
    # =========================================================================
    # TOPIC: CAPITAL
    # =========================================================================
    
    Component.CONSTRUCTION_DEBT: [
        "Has a construction lender been identified?",
        "Is a construction loan term sheet signed?",
        "Is the construction loan committed?",
        "Is the construction loan amount sufficient for project costs plus contingency?",
        "Does construction loan maturity cover build period plus buffer?",
        "Are drawdown conditions achievable?",
        "Is construction interest capitalized or funded?",
        "Is conversion to permanent financing defined?",
        # Embedded from BANKABILITY
        "Are construction loan conditions precedent achievable?",
    ],
    
    Component.TERM_DEBT: [
        "Has a term lender been identified (or same as construction)?",
        "Is a term loan term sheet signed?",
        "Is the term loan committed (or conversion terms defined)?",
        "Is the term loan amount sufficient for project needs?",
        "Is the DSCR coverage ratio within lender requirements?",
        "Are debt covenants achievable?",
        "Are debt service reserves appropriately sized?",
        "Is the loan maturity aligned with PPA tenor?",
        "Are balloon payment refinancing risks acceptable?",
        # Embedded from BANKABILITY
        "Are term loan conditions precedent achievable?",
    ],
    
    Component.EQUITY: [
        "Has the equity investor group been identified (sponsor and/or third-party)?",
        "Are equity commitments documented?",
        "Are equity commitments binding and unconditional?",
        "Is the funding timeline aligned with construction draws?",
        "Are equity conditions precedent achievable?",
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
        "Is domestic content achievable, or bonus credits not sought?",
        "Is energy community status confirmed, or bonus credits not sought?",
        "Is placed-in-service timing achievable for credit qualification?",
    ],
    
    Component.CAPITAL_SYNTHESIS: [
        "Do committed capital sources cover total project costs?",
        "Are funding timelines aligned across debt and equity sources?",
        "Does construction debt convert cleanly to term debt?",
        "Is there adequate downside resilience in the capital structure?",
        # Embedded from BANKABILITY
        "Are force majeure provisions consistent across key contracts?",
        "Are liability caps and indemnities appropriately allocated across contracts?",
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
        "Does the budget include adequate contingency?",
        "Are completion guarantees and delay LDs sufficient?",
        "Is the schedule achievable and aligned with COD requirements?",
        # Embedded from BANKABILITY
        "Are EPC contract assignment rights sufficient for lender security?",
        "Are EPC liability caps acceptable?",
    ],
    
    Component.EQUIPMENT_SOLAR: [
        "Have module suppliers been identified?",
        "Have inverter suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Are delivery timelines confirmed and aligned with construction?",
        "Are modules from Tier 1 manufacturers?",
        "Is the module technology bankable (proven at scale)?",
        "Are inverter suppliers reputable with adequate warranties?",
        "Is tracker technology proven, or fixed-tilt design used?",
        "Are equipment costs locked or adequately hedged?",
        # Embedded from LEGAL_EXPOSURE (supply chain)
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
        "Are availability guarantees adequate?",
        "Is gearbox/drivetrain reliability acceptable?",
        "Is foundation design proven for site conditions, or is this an onshore project?",
        "Are installation vessels available and contracted, or is this an onshore project?",
        "Are marine surveys completed, or is this an onshore project?",
        # Embedded from LEGAL_EXPOSURE (supply chain)
        "Are import duties budgeted for equipment?",
        "Is UFLPA/forced labor compliance documented for the supply chain?",
    ],
    
    Component.EQUIPMENT_STORAGE: [
        "Has battery chemistry been selected?",
        "Has a battery supplier been identified?",
        "Is a battery supply agreement executed?",
        "Is the battery chemistry bankable (proven at scale)?",
        "Is the cell supplier reputable?",
        "Are capacity and efficiency guarantees adequate?",
        "Is thermal management system designed?",
        "Is fire suppression system designed and code-compliant?",
        "Is NFPA 855 compliance confirmed?",
        # Embedded from LEGAL_EXPOSURE (supply chain)
        "Are import duties budgeted for equipment?",
        "Is UFLPA/forced labor compliance documented for the supply chain?",
    ],
    
    Component.EQUIPMENT_LFG: [
        "Has gas collection system been designed?",
        "Have equipment suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Is wellfield design appropriate for the landfill?",
        "Is siloxane treatment capacity adequate?",
        "Is H2S treatment capacity adequate?",
        "Is condensate management addressed?",
        "Are blower/compressor systems appropriately sized?",
    ],
    
    Component.EQUIPMENT_DIGESTER: [
        "Has digester vessel design been completed?",
        "Have equipment suppliers been identified?",
        "Are equipment supply contracts executed?",
        "Is digester design matched to feedstock characteristics?",
        "Is heating system capacity adequate?",
        "Is mixing system appropriate for the feedstock?",
        "Is H2S treatment capacity adequate?",
        "Is biogas storage sufficient?",
    ],
    
    Component.CONSTRUCTION_SYNTHESIS: [
        "Are EPC contract and equipment procurement aligned for successful delivery?",
        "Is the construction plan achievable within budget and schedule?",
    ],
    
    # =========================================================================
    # TOPIC: INTERCONNECTION
    # =========================================================================
    
    Component.GRID_CONNECTION: [
        "Has an interconnection application been submitted?",
        "Is queue position assigned?",
        "Has the system impact study been completed?",
        "Has the facilities study been completed?",
        "Is the interconnection agreement executed?",
        "Are network upgrade costs defined and budgeted?",
        "Is the interconnection timeline aligned with COD target?",
        "Are cost responsibility provisions acceptable?",
        "Is substation land secured, or utility-owned substation used?",
        # Embedded from BANKABILITY
        "Are interconnection agreement assignment rights sufficient for lenders?",
    ],
    
    Component.GRID_COMPLIANCE: [
        "Have ongoing grid compliance requirements been identified?",
        "Is NERC CIP compliance planned, or confirmed not applicable?",
        "Are grid service requirements (reactive power, etc.) achievable?",
        "Are transmission charges estimated and budgeted?",
        "Is cybersecurity planning adequate?",
    ],
    
    Component.PIPELINE_INJECTION: [
        "Has a pipeline injection point been identified?",
        "Is a pipeline injection agreement executed or in negotiation?",
        "Are gas upgrading costs budgeted to meet pipeline quality specs?",
        "Is LCFS pathway registration complete, or not applicable?",
        "Is RIN pathway confirmed, or not applicable?",
        "Are metering and quality monitoring systems specified?",
    ],
    
    Component.COLOCATION_INTEGRATION: [
        "Has regulatory treatment of the hybrid configuration been determined?",
        "Is interconnection treatment for the hybrid confirmed?",
        "Is dispatch optimization strategy defined?",
        "Is cost allocation between co-located assets clear?",
        "Are operating agreements between co-located assets executed?",
    ],
    
    Component.INTERCONNECTION_SYNTHESIS: [
        "Is the full interconnection pathway achievable on time and budget?",
        "Are grid/pipeline connection risks adequately mitigated?",
    ],
    
    # =========================================================================
    # TOPIC: OPERATIONS
    # =========================================================================
    
    Component.OPERATIONS_CONTRACTS: [
        "Has an O&M provider been identified?",
        "Is the O&M contract executed?",
        "Does the O&M provider have relevant experience?",
        "Are O&M costs within industry benchmarks?",
        "Are cost escalation provisions acceptable?",
        "Are equipment warranty terms adequate?",
        "Is the warranty claims process clear?",
    ],
    
    Component.LIFECYCLE_PLANNING: [
        "Have major maintenance requirements been identified?",
        "Is a major maintenance reserve account planned?",
        "Are battery augmentation costs budgeted, or not a storage project?",
        "Are spare parts provisions adequate?",
        "Is a decommissioning cost estimate completed?",
        "Is decommissioning bonding in place or planned?",
        "Are salvage value assumptions conservative?",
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
        "Is delay in startup (DSU) coverage adequate?",
        "Is property insurance in place or committed?",
        "Is business interruption coverage adequate?",
        "Are deductibles acceptable?",
        "Does coverage meet lender requirements?",
        "Are any coverage exclusions acceptable?",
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
        "Is key person risk mitigated?",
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
        "Is organized community opposition absent or manageable?",
        "Is political opposition absent or manageable?",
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
        # Embedded from LEGAL_EXPOSURE (project-level)
        "Is the project free of pending or threatened litigation?",
        "Is patent/IP infringement risk assessed and acceptable?",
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

