from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.line_string import LineString
from siri.models.point import Point
from siri.models.polygon import Polygon

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeometryArrayPropertyType:
    """
    If a feature has a property which takes an array of geometry elements
    as its value, this is called a geometry array property.

    A generic type for such a geometry property is
    GeometryArrayPropertyType. The elements are always contained inline in
    the array property, referencing geometry elements or arrays of geometry
    elements via XLinks is not supported.
    """

    polygon_or_line_string_or_point: list[Polygon | LineString | Point] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "Polygon",
                        "type": Polygon,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "LineString",
                        "type": LineString,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "Point",
                        "type": Point,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            },
        )
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
