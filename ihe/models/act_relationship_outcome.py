from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipOutcome(StrEnum):
    """
    specDomain: S10324 (C-0-T10317-S10324-cpt).
    """

    OBJC = "OBJC"
    OBJF = "OBJF"
    OUTC = "OUTC"
    GOAL = "GOAL"
    RISK = "RISK"
