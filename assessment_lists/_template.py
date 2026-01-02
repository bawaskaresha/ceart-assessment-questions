"""
Assessment Questions
"""

from enum import Enum
from typing import Dict, List


class Topic(Enum):
    """Topics from component list."""
    pass


class Component(Enum):
    """Components from component list."""
    pass


COMPONENT_TO_TOPIC: Dict[Component, Topic] = {}


COMPONENT_QUESTIONS: Dict[Component, List[str]] = {
    # =========================================================================
    # TOPIC: {TOPIC_NAME}
    # =========================================================================
    
    # Component.{COMPONENT}: [
    #     "Has {X} been identified?",
    #     "Is {X} executed?",
    #     "Is {X} adequate?",
    # ],
    #
    # Component.{TOPIC}_SYNTHESIS: [
    #     "Is {integration question}?",
    # ],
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
