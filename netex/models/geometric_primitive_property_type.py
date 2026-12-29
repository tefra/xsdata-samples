from __future__ import annotations

from dataclasses import dataclass, field

from .line_string import LineString
from .nil_reason_enumeration_value import NilReasonEnumerationValue
from .point_1 import Point1
from .polygon import Polygon

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeometricPrimitivePropertyType:
    """
    A property that has a geometric primitive as its value domain may
    either be an appropriate geometry element encapsulated in an element of
    this type or an XLink reference to a remote geometry element (where
    remote includes geometry elements located elsewhere in the same
    document).

    Either the reference or the contained element shall be given, but
    neither both nor none.
    """

    abstract_surface_or_abstract_curve_or_abstract_geometric_primitive: (
        Polygon | LineString | Point1 | None
    ) = field(
        default=None,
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
                    "type": Point1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
        },
    )
