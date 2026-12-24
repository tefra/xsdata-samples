from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class AcknowledgementDetailType(StrEnum):
    """
    vocSet: T19358 (C-0-T19358-cpt).
    """

    E = "E"
    I = "I"
    W = "W"
