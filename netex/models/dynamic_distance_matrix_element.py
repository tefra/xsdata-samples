from __future__ import annotations

from dataclasses import dataclass, field

from .dynamic_distance_matrix_element_version_structure import (
    DynamicDistanceMatrixElementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DynamicDistanceMatrixElement(
    DynamicDistanceMatrixElementVersionStructure
):
    """
    A dynamic free-standing distance matrix element.

    Used when a pre-computed distance matrix element is not feasible.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
