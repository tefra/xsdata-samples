from __future__ import annotations

from dataclasses import dataclass, field

from .location_structure_2 import LocationStructure2

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BoundingBoxStructure2:
    """
    Defines a bounding box using two corner points.

    GML terminology.

    Attributes:
        upper_left: A geospatial point. Upper Left corner. .
        lower_right: A geospatial point. Lower right corner. .
    """

    class Meta:
        name = "BoundingBoxStructure"

    upper_left: LocationStructure2 = field(
        metadata={
            "name": "UpperLeft",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    lower_right: LocationStructure2 = field(
        metadata={
            "name": "LowerRight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
