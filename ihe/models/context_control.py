from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ContextControl(StrEnum):
    """
    vocSet: T16478 (C-0-T16478-cpt).
    """

    AN = "AN"
    AP = "AP"
    ON = "ON"
    OP = "OP"
