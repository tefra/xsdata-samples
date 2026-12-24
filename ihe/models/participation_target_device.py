from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationTargetDevice(StrEnum):
    """
    specDomain: S10298 (C-0-T10901-S21573-S10286-S10298-cpt).
    """

    DEV = "DEV"
    NRD = "NRD"
    RDV = "RDV"
