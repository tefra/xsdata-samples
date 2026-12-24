from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationTargetSubject(StrEnum):
    """
    specDomain: S10287 (C-0-T10901-S21573-S10286-S10287-cpt).
    """

    SBJ = "SBJ"
    SPC = "SPC"
