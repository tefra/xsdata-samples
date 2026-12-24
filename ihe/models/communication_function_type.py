from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class CommunicationFunctionType(StrEnum):
    """
    vocSet: T16031 (C-0-T16031-cpt).
    """

    RCV = "RCV"
    RSP = "RSP"
    SND = "SND"
