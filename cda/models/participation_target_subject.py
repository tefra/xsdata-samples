from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationTargetSubject(StrEnum):
    """
    specDomain: V19584 (C-0-D10901-V10286-V19584-cpt).
    """

    SBJ = "SBJ"
    SPC = "SPC"
