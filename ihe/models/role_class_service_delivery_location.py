from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassServiceDeliveryLocation(StrEnum):
    """
    specDomain: S16927 (C-0-T11555-S13940-A19313-A19105-S16927-cpt).
    """

    SDLOC = "SDLOC"
    DSDLOC = "DSDLOC"
    ISDLOC = "ISDLOC"
