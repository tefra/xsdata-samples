from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


class SequenceRuleEnumeration(StrEnum):
    LINEAR = "Linear"
    BOUSTROPHEDONIC = "Boustrophedonic"
    CANTOR_DIAGONAL = "Cantor-diagonal"
    SPIRAL = "Spiral"
    MORTON = "Morton"
    HILBERT = "Hilbert"
