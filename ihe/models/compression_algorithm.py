from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class CompressionAlgorithm(StrEnum):
    """
    vocSet: T10620 (C-0-T10620-cpt).
    """

    Z = "Z"
    DF = "DF"
    GZ = "GZ"
    ZL = "ZL"
