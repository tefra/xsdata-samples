from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipHasComponent(StrEnum):
    """
    specDomain: S10318 (C-0-T10317-S10318-cpt).
    """

    COMP = "COMP"
    ARR = "ARR"
    DEP = "DEP"
    CTRLV = "CTRLV"
