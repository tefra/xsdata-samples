from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationVerifier(StrEnum):
    """
    specDomain: S10259 (C-0-T10901-S21573-S10259-cpt).
    """

    VRF = "VRF"
    AUTHEN = "AUTHEN"
    LA = "LA"
