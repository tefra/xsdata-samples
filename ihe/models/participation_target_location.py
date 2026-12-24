from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationTargetLocation(StrEnum):
    """
    specDomain: S10302 (C-0-T10901-S21573-S10302-cpt).
    """

    LOC = "LOC"
    DST = "DST"
    ELOC = "ELOC"
    ORG = "ORG"
    RML = "RML"
    VIA = "VIA"
