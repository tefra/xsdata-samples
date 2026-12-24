from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationInformationRecipient(StrEnum):
    """
    specDomain: S10263 (C-0-T10901-S21573-S10263-cpt).
    """

    IRCP = "IRCP"
    REFB = "REFB"
    REFT = "REFT"
    PRCP = "PRCP"
    TRC = "TRC"
    NOT = "NOT"
