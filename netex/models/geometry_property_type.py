from __future__ import annotations

from dataclasses import dataclass, field

from .line_string import LineString
from .multi_surface import MultiSurface
from .nil_reason_enumeration_value import NilReasonEnumerationValue
from .point_1 import Point1
from .polygon import Polygon

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeometryPropertyType:
    """
    A geometric property may either be any geometry element encapsulated in
    an element of this type or an XLink reference to a remote geometry
    element (where remote includes geometry elements located elsewhere in
    the same or another document).

    Note that either the reference or the contained element shall be given,
    but not both or none. If a feature has a property that takes a geometry
    element as its value, this is called a geometry property. A generic
    type for such a geometry property is GeometryPropertyType.
    """

    choice: MultiSurface | Polygon | LineString | Point1 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MultiSurface",
                    "type": MultiSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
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
                    "type": Point1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
