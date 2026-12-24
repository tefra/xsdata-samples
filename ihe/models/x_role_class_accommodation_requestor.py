from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XRoleClassAccommodationRequestor(StrEnum):
    """
    abstDomain: A19382 (C-0-T11555-A19382-cpt).
    """

    AGNT = "AGNT"
    PROV = "PROV"
    PAT = "PAT"
    PRS = "PRS"
