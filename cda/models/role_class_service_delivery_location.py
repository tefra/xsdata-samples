from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassServiceDeliveryLocation(StrEnum):
    """
    specDomain: V16927 (C-0-D11555-V13940-V19313-V19105-V16927-cpt).
    """

    SDLOC = "SDLOC"
    DSDLOC = "DSDLOC"
    ISDLOC = "ISDLOC"
