from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipHasComponent(StrEnum):
    """
    specDomain: V10318 (C-0-D10317-V10318-cpt).
    """

    COMP = "COMP"
    ARR = "ARR"
    CTRLV = "CTRLV"
    DEP = "DEP"
