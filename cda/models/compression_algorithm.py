from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class CompressionAlgorithm(StrEnum):
    """
    vocSet: D10620 (C-0-D10620-cpt).
    """

    DF = "DF"
    GZ = "GZ"
    Z = "Z"
    ZL = "ZL"
