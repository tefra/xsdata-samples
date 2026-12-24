from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipFulfills(StrEnum):
    """
    specDomain: S10342 (C-0-T10317-S10337-S10342-cpt).
    """

    FLFS = "FLFS"
    OCCR = "OCCR"
    OREF = "OREF"
    SCH = "SCH"
