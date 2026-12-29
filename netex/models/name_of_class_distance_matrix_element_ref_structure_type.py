from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDistanceMatrixElementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DistanceMatrixElement.
    """

    DISTANCE_MATRIX_ELEMENT = "DistanceMatrixElement"
    DYNAMIC_DISTANCE_MATRIX_ELEMENT = "DynamicDistanceMatrixElement"
