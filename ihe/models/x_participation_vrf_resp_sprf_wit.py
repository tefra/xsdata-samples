from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XParticipationVrfRespSprfWit(StrEnum):
    """
    abstDomain: A19083 (C-0-T10901-A19083-cpt).
    """

    RESP = "RESP"
    SPRF = "SPRF"
    VRF = "VRF"
    WIT = "WIT"
