from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class TypeOfActivatedJourneyEnumeration(StrEnum):
    VIRTUAL_LINE_JOURNEY = "virtualLineJourney"
    OTHER_FLEXIBLE_JOURNEY = "otherFlexibleJourney"
    PLANED_REPLACEMENT = "planedReplacement"
    PLANED_REINFORCEMENT = "planedReinforcement"
    OTHER = "other"
