from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.bounding_box_structure import BoundingBoxStructure
from siri.models.circular_area_structure import CircularAreaStructure
from siri.models.polygon import Polygon

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FlexibleAreaStructure:
    """
    Bounding box, circular area or gml:polyon of the area where stops of a
    flexible service are called. (since SIRI 2.1) A flexible area is used
    in cases where a pre-booked service allows pick-up/drop-off anywhere in
    a designated area and provides a possible interchange to a
    higher-frequency service.
    """

    bounding_box_or_circular_area_or_polygon: (
        BoundingBoxStructure | CircularAreaStructure | Polygon
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BoundingBox",
                    "type": BoundingBoxStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "CircularArea",
                    "type": CircularAreaStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Polygon",
                    "type": Polygon,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        }
    )
