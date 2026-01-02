"""
Assessment Questions for Component Taxonomy v9

Changes from v8b:
- Split DEBT_FINANCING → CONSTRUCTION_DEBT + TERM_DEBT
- Moved COMMUNITY_RELATIONS from SPONSOR → new COMMUNITY topic
- Consolidated CONTAMINATION + PROTECTED_RESOURCES + SITE_MITIGATION → ENVIRONMENTAL_STUDIES
- Updated topic and component enums accordingly

Criteria applied:
- #5 Garbage Detection: Missing info fails; documented N/A passes
- #6 Binary Format: Yes/No questions
- #7 Answer Directionality: Yes = pass, No = fail
- #13 Question Density: Multiple questions per component
- #14 Progressive Levels: Early stage → Late stage progression
- #16 No Redundancy: No duplicate coverage
- #21 Documentation Reasonableness: Well-run projects would have this documented
"""

from enum import Enum
from typing import Dict, List


class Topic(Enum):
    """Topics from component list v9."""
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
    COMMUNITY = "COMMUNITY"  # New in v9
    PROJECT = "PROJECT"


class Component(Enum):
    """Components from component list v9."""
    # SITE
    LAND_CONTROL = "LAND_CONTROL"
    SITE_CHARACTERISTICS = "SITE_CHARACTERISTICS"
    ENVIRONMENTAL_STUDIES = "ENVIRONMENTAL_STUDIES"  # Consolidated in v9
    SITE_SYNTHESIS = "SITE_SYNTHESIS"
    
    # PERMITTING
    LOCAL_APPROVALS = "LOCAL_APPROVALS"
    MAJOR_REVIEWS = "MAJOR_REVIEWS"
    PERMITTING_SYNTHESIS = "PERMITTING_SYNTHESIS"
    
    # RESOURCE
    RESOURCE_SOLAR = "RESOURCE_SOLAR"
    RESOURCE_WIND = "RESOURCE_WIND"
    RESOURCE_BIOGAS = "RESOURCE_BIOGAS"
    RESOURCE_SYNTHESIS = "RESOURCE_SYNTHESIS"
    
    # OFFTAKE
    CONTRACTED_REVENUE = "CONTRACTED_REVENUE"
    MERCHANT_EXPOSURE = "MERCHANT_EXPOSURE"
    OFFTAKER_CREDIT = "OFFTAKER_CREDIT"
    OFFTAKE_STORAGE = "OFFTAKE_STORAGE"
    OFFTAKE_COMMUNITY = "OFFTAKE_COMMUNITY"
    OFFTAKE_SYNTHESIS = "OFFTAKE_SYNTHESIS"
    
    # CAPITAL (debt split in v9)
    CONSTRUCTION_DEBT = "CONSTRUCTION_DEBT"  # New in v9
    TERM_DEBT = "TERM_DEBT"  # New in v9
    EQUITY = "EQUITY"
    TAX_CREDITS = "TAX_CREDITS"
    BANKABILITY = "BANKABILITY"
    LEGAL_EXPOSURE = "LEGAL_EXPOSURE"
    CAPITAL_SYNTHESIS = "CAPITAL_SYNTHESIS"
    
    # CONSTRUCTION
    EPC_EXECUTION = "EPC_EXECUTION"
    EQUIPMENT_SOLAR = "EQUIPMENT_SOLAR"
    EQUIPMENT_WIND = "EQUIPMENT_WIND"
    EQUIPMENT_STORAGE = "EQUIPMENT_STORAGE"
    EQUIPMENT_BIOGAS = "EQUIPMENT_BIOGAS"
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
    
    # SPONSOR (community moved out in v9)
    DEVELOPER_CAPABILITY = "DEVELOPER_CAPABILITY"
    SPONSOR_SYNTHESIS = "SPONSOR_SYNTHESIS"
    
    # COMMUNITY (new topic in v9)
    COMMUNITY_RELATIONS = "COMMUNITY_RELATIONS"
    COMMUNITY_SYNTHESIS = "COMMUNITY_SYNTHESIS"
    
    # PROJECT
    PROJECT_SYNTHESIS = "PROJECT_SYNTHESIS"


COMPONENT_TO_TOPIC: Dict[Component, Topic] = {
    # SITE
    Component.LAND_CONTROL: Topic.SITE,
    Component.SITE_CHARACTERISTICS: Topic.SITE,
    Component.ENVIRONMENTAL_STUDIES: Topic.SITE,
    Component.SITE_SYNTHESIS: Topic.SITE,
    
    # PERMITTING
    Component.LOCAL_APPROVALS: Topic.PERMITTING,
    Component.MAJOR_REVIEWS: Topic.PERMITTING,
    Component.PERMITTING_SYNTHESIS: Topic.PERMITTING,
    
    # RESOURCE
    Component.RESOURCE_SOLAR: Topic.RESOURCE,
    Component.RESOURCE_WIND: Topic.RESOURCE,
    Component.RESOURCE_BIOGAS: Topic.RESOURCE,
    Component.RESOURCE_SYNTHESIS: Topic.RESOURCE,
    
    # OFFTAKE
    Component.CONTRACTED_REVENUE: Topic.OFFTAKE,
    Component.MERCHANT_EXPOSURE: Topic.OFFTAKE,
    Component.OFFTAKER_CREDIT: Topic.OFFTAKE,
    Component.OFFTAKE_STORAGE: Topic.OFFTAKE,
    Component.OFFTAKE_COMMUNITY: Topic.OFFTAKE,
    Component.OFFTAKE_SYNTHESIS: Topic.OFFTAKE,
    
    # CAPITAL
    Component.CONSTRUCTION_DEBT: Topic.CAPITAL,
    Component.TERM_DEBT: Topic.CAPITAL,
    Component.EQUITY: Topic.CAPITAL,
    Component.TAX_CREDITS: Topic.CAPITAL,
    Component.BANKABILITY: Topic.CAPITAL,
    Component.LEGAL_EXPOSURE: Topic.CAPITAL,
    Component.CAPITAL_SYNTHESIS: Topic.CAPITAL,
    
    # CONSTRUCTION
    Component.EPC_EXECUTION: Topic.CONSTRUCTION,
    Component.EQUIPMENT_SOLAR: Topic.CONSTRUCTION,
    Component.EQUIPMENT_WIND: Topic.CONSTRUCTION,
    Component.EQUIPMENT_STORAGE: Topic.CONSTRUCTION,
    Component.EQUIPMENT_BIOGAS: Topic.CONSTRUCTION,
    Component.CONSTRUCTION_SYNTHESIS: Topic.CONSTRUCTION,
    
    # INTERCONNECTION
    Component.GRID_CONNECTION: Topic.INTERCONNECTION,
    Component.GRID_COMPLIANCE: Topic.INTERCONNECTION,
    Component.PIPELINE_INJECTION: Topic.INTERCONNECTION,
    Component.COLOCATION_INTEGRATION: Topic.INTERCONNECTION,
    Component.INTERCONNECTION_SYNTHESIS: Topic.INTERCONNECTION,
    
    # OPERATIONS
    Component.OPERATIONS_CONTRACTS: Topic.OPERATIONS,
    Component.LIFECYCLE_PLANNING: Topic.OPERATIONS,
    Component.OPERATIONS_SYNTHESIS: Topic.OPERATIONS,
    
    # INSURANCE
    Component.INSURANCE: Topic.INSURANCE,
    Component.INSURANCE_SYNTHESIS: Topic.INSURANCE,
    
    # SPONSOR
    Component.DEVELOPER_CAPABILITY: Topic.SPONSOR,
    Component.SPONSOR_SYNTHESIS: Topic.SPONSOR,
    
    # COMMUNITY
    Component.COMMUNITY_RELATIONS: Topic.COMMUNITY,
    Component.COMMUNITY_SYNTHESIS: Topic.COMMUNITY,
    
    # PROJECT
    Component.PROJECT_SYNTHESIS: Topic.PROJECT,
}


# Routing information for technology-specific components
COMPONENT_ROUTING: Dict[Component, List[str]] = {
    Component.RESOURCE_SOLAR: ["solar"],
    Component.RESOURCE_WIND: ["wind"],
    Component.RESOURCE_BIOGAS: ["lfg", "digester"],
    Component.EQUIPMENT_SOLAR: ["solar"],
    Component.EQUIPMENT_WIND: ["wind", "offshore_wind"],
    Component.EQUIPMENT_STORAGE: ["storage"],
    Component.EQUIPMENT_BIOGAS: ["lfg", "digester"],
    Component.OFFTAKE_STORAGE: ["storage"],
    Component.OFFTAKE_COMMUNITY: ["community_solar"],
    Component.PIPELINE_INJECTION: ["rng"],
    Component.COLOCATION_INTEGRATION: ["hybrid"],
}


COMPONENT_QUESTIONS: Dict[Component, List[str]] = {
    
    # =========================================================================
    # TOPIC: SITE
    # =========================================================================
    
    Component.LAND_CONTROL: [
        # Early stage
        "Has a site control agreement been executed or is exclusivity documented?",
        # Progression
        "Does site control extend through the projected operating period?",
        "Are landowner termination rights limited to defined cause events?",
        # Quality
        "Has a title report been obtained showing no material encumbrances?",
        "Are mineral rights addressed or confirmed not to create project risk?",
        "Are decommissioning obligations defined and acceptable?",
    ],
    
    Component.SITE_CHARACTERISTICS: [
        # Early stage
        "Has a preliminary site layout been developed?",
        # Progression
        "Have topographic and boundary surveys been completed?",
        "Have geotechnical studies been completed for foundation design?",
        # Quality
        "Are access roads and easements sufficient for construction and operations?",
        "Is the site outside FEMA flood zones, or are flood risks mitigated?",
        "Do setbacks and height limits allow the planned project capacity?",
    ],
    
    Component.ENVIRONMENTAL_STUDIES: [
        # Contamination - Early stage
        "Has a Phase I Environmental Site Assessment been completed?",
        # Contamination - Progression
        "If Phase I identified RECs, has a Phase II investigation been completed or confirmed not required?",
        # Contamination - Quality
        "Are any required remediation costs estimated and budgeted?",
        "Is environmental liability appropriately allocated in site agreements?",
        # Protected resources - Early stage
        "Has a desktop review of protected species and habitats been completed?",
        # Protected resources - Progression
        "Have required biological surveys been completed or confirmed not required?",
        "Have required cultural/archaeological surveys been completed or confirmed not required?",
        "Has tribal consultation been initiated or confirmed not required?",
        # Protected resources - Quality
        "Is there a clear path to compliance for any identified species issues?",
        "Are wetland boundaries delineated and avoidance or mitigation planned, or wetlands confirmed absent?",
        # Mitigation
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
        # Early stage
        "Is the site appropriately zoned, or is a zoning change pathway identified?",
        "Has a pre-application meeting with the planning authority occurred?",
        # Progression
        "Has a conditional use permit or equivalent been approved, or confirmed not required?",
        "Have building permits been approved or is the application submitted?",
        # Quality
        "Are permit conditions acceptable and achievable?",
        "Has the appeal period expired or are appeals resolved?",
    ],
    
    Component.MAJOR_REVIEWS: [
        # Early stage
        "Has the applicable environmental review pathway been identified (NEPA/CEQA/state), or confirmed not required?",
        # Progression
        "Has the required environmental review been completed or is completion timeline clear?",
        "Have federal land permits been obtained, or confirmed not required?",
        # Quality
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
        # Early stage
        "Has a solar resource assessment been completed for the site?",
        # Progression
        "Is the resource assessment site-specific (not regional estimates)?",
        "Has an independent engineer reviewed the production estimate?",
        # Quality
        "Are shading losses analyzed and incorporated?",
        "Are DC/AC ratio and clipping losses appropriately modeled?",
        "Are degradation assumptions within industry norms?",
        "Are P50 and P90 production estimates documented?",
    ],
    
    Component.RESOURCE_WIND: [
        # Early stage
        "Has a wind resource assessment been completed for the site?",
        # Progression
        "Is at least 12 months of on-site met tower data available?",
        "Has an independent engineer reviewed the production estimate?",
        # Quality
        "Are wake losses modeled using appropriate tools?",
        "Are turbulence and wind shear appropriately characterized?",
        "Are icing and extreme wind events assessed, or confirmed not applicable?",
        "Are P50 and P90 production estimates documented?",
        # Wind-specific permitting
        "Have FAA determinations been obtained or confirmed not required?",
        "Have noise study requirements been satisfied?",
    ],
    
    Component.RESOURCE_BIOGAS: [
        # Early stage
        "Has the gas resource or feedstock supply been characterized?",
        # Progression (LFG)
        "Is historical LFG production data available, or is this a digester project?",
        "Are decline curve projections documented, or is this a digester project?",
        # Progression (Digester)
        "Are feedstock supply agreements executed or in advanced negotiation, or is this an LFG project?",
        "Is feedstock quality variability understood and manageable, or is this an LFG project?",
        # Quality
        "Is methane content sufficient and stable for the intended use?",
        "Are backup feedstock sources identified, or is this an LFG project?",
    ],
    
    Component.RESOURCE_SYNTHESIS: [
        "Is the production estimate consistent with resource data and design assumptions?",
        "Has an independent party validated the resource-to-production methodology?",
    ],
    
    # =========================================================================
    # TOPIC: OFFTAKE
    # =========================================================================
    
    Component.CONTRACTED_REVENUE: [
        # Early stage
        "Has a power offtaker been identified?",
        "Has a REC buyer been identified, or are RECs not material to project revenue?",
        # Progression
        "Is a PPA term sheet signed?",
        "Is the PPA executed?",
        "Is the REC contract executed, or are RECs not material to project revenue?",
        # Quality
        "Is the PPA term sufficient for debt amortization?",
        "Are curtailment provisions acceptable (compensated or capped)?",
        "Are termination provisions limited to defined cause events?",
    ],
    
    Component.MERCHANT_EXPOSURE: [
        # Early stage
        "Has the merchant revenue share been quantified?",
        # Quality
        "Is merchant exposure acceptable relative to debt service coverage?",
        "Is an independent price forecast available for merchant assumptions?",
        "Is basis risk between the project node and market hub understood?",
        "Are curtailment risks for uncontracted energy quantified?",
    ],
    
    Component.OFFTAKER_CREDIT: [
        # Early stage
        "Has offtaker creditworthiness been assessed?",
        # Quality
        "Is the offtaker investment grade, or is credit enhancement in place?",
        "Are parent guarantees or collateral obtained, or confirmed not required?",
        "Is counterparty credit risk acceptable to lenders?",
    ],
    
    Component.OFFTAKE_STORAGE: [
        # Early stage
        "Has the storage revenue model been defined (tolling, merchant, capacity)?",
        # Progression
        "Are capacity market revenue streams confirmed, or not part of revenue model?",
        "Are tolling or offtake agreements executed, or not part of revenue model?",
        # Quality
        "Is the revenue stacking strategy validated by market analysis?",
        "Is the dispatch optimization approach defined?",
        "Are grid service requirements understood and achievable?",
    ],
    
    Component.OFFTAKE_COMMUNITY: [
        # Early stage
        "Has a subscriber acquisition strategy been defined?",
        # Progression
        "Is a subscriber management provider contracted?",
        # Quality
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
        # Early stage
        "Has a construction lender been identified?",
        # Progression
        "Is a construction loan term sheet signed?",
        "Is the construction loan committed?",
        # Quality
        "Is the construction loan amount sufficient for project costs plus contingency?",
        "Does construction loan maturity cover build period plus buffer?",
        "Are drawdown conditions achievable?",
        "Is construction interest capitalized or funded?",
        "Is conversion to permanent financing defined?",
    ],
    
    Component.TERM_DEBT: [
        # Early stage
        "Has a term lender been identified (or same as construction)?",
        # Progression
        "Is a term loan term sheet signed?",
        "Is the term loan committed (or conversion terms defined)?",
        # Quality
        "Is the term loan amount sufficient for project needs?",
        "Is the DSCR coverage ratio within lender requirements?",
        "Are debt covenants achievable?",
        "Are debt service reserves appropriately sized?",
        "Is the loan maturity aligned with PPA tenor?",
        "Are balloon payment refinancing risks acceptable?",
    ],
    
    Component.EQUITY: [
        # Early stage
        "Has a sponsor equity investor been identified?",
        "Has a tax equity investor been identified, or is tax equity not part of the capital structure?",
        # Progression
        "Is sponsor equity commitment documented?",
        "Is tax equity term sheet signed, or is tax equity not part of the capital structure?",
        "Is tax equity committed, or is tax equity not part of the capital structure?",
        # Quality
        "Is the equity commitment binding and unconditional?",
        "Is the funding timeline aligned with construction draws?",
        "Is the tax equity structure finalized (partnership flip, etc.), or is tax equity not used?",
    ],
    
    Component.TAX_CREDITS: [
        # Early stage
        "Has ITC/PTC eligibility been confirmed for the technology?",
        # Progression
        "Has a tax advisor provided an opinion on credit qualification?",
        # Quality
        "Are prevailing wage requirements being met, or bonus credits not sought?",
        "Is domestic content achievable, or bonus credits not sought?",
        "Is energy community status confirmed, or bonus credits not sought?",
        "Is placed-in-service timing achievable for credit qualification?",
    ],
    
    Component.BANKABILITY: [
        # Early stage
        "Have key project contracts been identified?",
        # Progression
        "Have project contracts been reviewed by lender's counsel?",
        # Quality
        "Are conditions precedent achievable and within sponsor control?",
        "Are force majeure provisions consistent across contracts?",
        "Are default and termination provisions acceptable to lenders?",
        "Are assignment rights sufficient for lender security interests?",
        "Are liability caps and indemnities appropriately allocated?",
    ],
    
    Component.LEGAL_EXPOSURE: [
        # Early stage
        "Has litigation exposure been assessed?",
        # Quality
        "Is the project free of pending or threatened litigation?",
        "Is patent/IP infringement risk assessed and acceptable?",
        "Are import duties budgeted for applicable equipment?",
        "Is UFLPA/forced labor compliance documented for equipment supply chain?",
        "Are customs and import risks manageable?",
    ],
    
    Component.CAPITAL_SYNTHESIS: [
        "Do committed capital sources cover total project costs?",
        "Are funding timelines aligned across construction debt, term debt, and equity?",
        "Does construction debt convert cleanly to term debt?",
        "Is there adequate downside resilience in the capital structure?",
    ],
    
    # =========================================================================
    # TOPIC: CONSTRUCTION
    # =========================================================================
    
    Component.EPC_EXECUTION: [
        # Early stage
        "Has an EPC contractor been identified?",
        # Progression
        "Is the EPC contractor under contract?",
        "Is the construction budget finalized?",
        "Is the construction schedule finalized with critical path identified?",
        # Quality
        "Does the contractor have relevant experience and track record?",
        "Is the contractor financially stable (bonding capacity, balance sheet)?",
        "Does the budget include adequate contingency?",
        "Are completion guarantees and delay LDs sufficient?",
        "Is the schedule achievable and aligned with COD requirements?",
    ],
    
    Component.EQUIPMENT_SOLAR: [
        # Early stage
        "Have module suppliers been identified?",
        "Have inverter suppliers been identified?",
        # Progression
        "Are equipment supply contracts executed?",
        "Are delivery timelines confirmed and aligned with construction?",
        # Quality
        "Are modules from Tier 1 manufacturers?",
        "Is the module technology bankable (proven at scale)?",
        "Are inverter suppliers reputable with adequate warranties?",
        "Is tracker technology proven, or fixed-tilt design used?",
        "Are equipment costs locked or adequately hedged?",
    ],
    
    Component.EQUIPMENT_WIND: [
        # Early stage
        "Has a turbine model been selected?",
        "Has a turbine supplier been identified?",
        # Progression
        "Is a turbine supply agreement executed?",
        "Are delivery timelines confirmed?",
        # Quality
        "Is the turbine model bankable (proven reliability)?",
        "Is the manufacturer financially stable and reputable?",
        "Are availability guarantees adequate?",
        "Is gearbox/drivetrain reliability acceptable?",
        # Offshore-specific
        "Is foundation design proven for site conditions, or is this an onshore project?",
        "Are installation vessels available and contracted, or is this an onshore project?",
        "Are marine surveys completed, or is this an onshore project?",
    ],
    
    Component.EQUIPMENT_STORAGE: [
        # Early stage
        "Has battery chemistry been selected?",
        "Has a battery supplier been identified?",
        # Progression
        "Is a battery supply agreement executed?",
        # Quality
        "Is the battery chemistry bankable (proven at scale)?",
        "Is the cell supplier reputable?",
        "Are capacity and efficiency guarantees adequate?",
        "Is thermal management system designed?",
        "Is fire suppression system designed and code-compliant?",
        # Storage-specific permitting
        "Is NFPA 855 compliance confirmed?",
    ],
    
    Component.EQUIPMENT_BIOGAS: [
        # Early stage
        "Has gas processing equipment been specified?",
        "Have equipment suppliers been identified?",
        # Progression
        "Are equipment supply contracts executed?",
        # Quality
        "Is siloxane/H2S treatment capacity adequate?",
        "Is condensate management addressed?",
        "Is digester design matched to feedstock characteristics, or is this an LFG project?",
        "Are equipment performance guarantees adequate?",
    ],
    
    Component.CONSTRUCTION_SYNTHESIS: [
        "Are EPC contract and equipment procurement aligned for successful delivery?",
        "Is the construction plan achievable within budget and schedule?",
    ],
    
    # =========================================================================
    # TOPIC: INTERCONNECTION
    # =========================================================================
    
    Component.GRID_CONNECTION: [
        # Early stage
        "Has an interconnection application been submitted?",
        "Is queue position assigned?",
        # Progression
        "Has the system impact study been completed?",
        "Has the facilities study been completed?",
        "Is the interconnection agreement executed?",
        # Quality
        "Are network upgrade costs defined and budgeted?",
        "Is the interconnection timeline aligned with COD target?",
        "Are cost responsibility provisions acceptable?",
        "Is substation land secured, or utility-owned substation used?",
    ],
    
    Component.GRID_COMPLIANCE: [
        # Early stage
        "Have ongoing grid compliance requirements been identified?",
        # Quality
        "Is NERC CIP compliance planned, or confirmed not applicable?",
        "Are grid service requirements (reactive power, etc.) achievable?",
        "Are transmission charges estimated and budgeted?",
        "Is cybersecurity planning adequate?",
    ],
    
    Component.PIPELINE_INJECTION: [
        # Early stage
        "Has a pipeline injection point been identified?",
        # Progression
        "Is a pipeline injection agreement executed or in negotiation?",
        # Quality
        "Are gas upgrading costs budgeted to meet pipeline quality specs?",
        "Is LCFS pathway registration complete, or not applicable?",
        "Is RIN pathway confirmed, or not applicable?",
        "Are metering and quality monitoring systems specified?",
    ],
    
    Component.COLOCATION_INTEGRATION: [
        # Early stage
        "Has regulatory treatment of the hybrid configuration been determined?",
        # Progression
        "Is interconnection treatment for the hybrid confirmed?",
        # Quality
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
        # Early stage
        "Has an O&M provider been identified?",
        # Progression
        "Is the O&M contract executed?",
        # Quality
        "Does the O&M provider have relevant experience?",
        "Are O&M costs within industry benchmarks?",
        "Are cost escalation provisions acceptable?",
        "Are equipment warranty terms adequate?",
        "Is the warranty claims process clear?",
    ],
    
    Component.LIFECYCLE_PLANNING: [
        # Early stage
        "Have major maintenance requirements been identified?",
        # Quality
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
        # Construction phase
        "Is builder's risk insurance in place or committed?",
        "Is delay in startup (DSU) coverage adequate?",
        # Operations phase
        "Is property insurance in place or committed?",
        "Is business interruption coverage adequate?",
        # Quality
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
        # Experience
        "Does the developer have experience with this technology type?",
        "Does the developer have a track record of successfully financed projects?",
        # Quality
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
    # TOPIC: COMMUNITY (new in v9)
    # =========================================================================
    
    Component.COMMUNITY_RELATIONS: [
        # Early stage
        "Has community engagement been conducted?",
        # Quality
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
    ],
}


def get_question_counts():
    """Return question counts by type."""
    core = sum(
        len(q) for c, q in COMPONENT_QUESTIONS.items() 
        if not c.value.endswith("_SYNTHESIS")
    )
    synthesis = sum(
        len(q) for c, q in COMPONENT_QUESTIONS.items() 
        if c.value.endswith("_SYNTHESIS")
    )
    return {"core": core, "synthesis": synthesis, "total": core + synthesis}


def get_questions_by_topic():
    """Return question counts by topic."""
    topic_counts = {}
    for comp, questions in COMPONENT_QUESTIONS.items():
        topic = COMPONENT_TO_TOPIC[comp]
        if topic not in topic_counts:
            topic_counts[topic] = {"core": 0, "synthesis": 0}
        if comp.value.endswith("_SYNTHESIS"):
            topic_counts[topic]["synthesis"] += len(questions)
        else:
            topic_counts[topic]["core"] += len(questions)
    return topic_counts


def get_routed_questions():
    """Return count of questions in routed components."""
    routed = 0
    universal = 0
    for comp, questions in COMPONENT_QUESTIONS.items():
        if comp in COMPONENT_ROUTING:
            routed += len(questions)
        else:
            universal += len(questions)
    return {"routed": routed, "universal": universal}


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
    print(f"Questions: Core={counts['core']}, Synthesis={counts['synthesis']}, Total={counts['total']}")
    
    print("\nBy topic:")
    for topic, tc in get_questions_by_topic().items():
        print(f"  {topic.value}: {tc['core']} core + {tc['synthesis']} synthesis")
    
    routed = get_routed_questions()
    print(f"\nRouting: {routed['universal']} universal, {routed['routed']} routed")
    
    issues = validate()
    print(f"\n{'✅ Valid' if not issues else f'❌ Issues: {issues}'}")

