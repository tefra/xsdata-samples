from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.location_structure import LocationStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class BoundingBoxStructure:
    """
    Defines a bounding box using two corner points.

    GML terminology. (since SIRI 2.0).

    :ivar upper_left: Upper Left corner as a geospatial point.
    :ivar lower_right: Lower right corner as a geospatial point.
    """

    upper_left: LocationStructure = field(
        metadata={
            "name": "UpperLeft",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    lower_right: LocationStructure = field(
        metadata={
            "name": "LowerRight",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
