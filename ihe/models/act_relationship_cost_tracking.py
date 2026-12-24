from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipCostTracking(StrEnum):
    """
    abstDomain: A19610 (C-0-T10317-S10329-A14900-A19610-cpt).
    """

    CHRG = "CHRG"
    COST = "COST"
