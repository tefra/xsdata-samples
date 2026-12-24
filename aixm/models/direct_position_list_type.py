from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectPositionListType:
    """
    posList instances (and other instances with the content model specified
    by DirectPositionListType) hold the coordinates for a sequence of
    direct positions within the same coordinate reference system (CRS). if
    no srsName attribute is given, the CRS shall be specified as part of
    the larger context this geometry element is part of, typically a
    geometric object like a point, curve, etc.

    The optional attribute count specifies the number of direct positions
    in the list. If the attribute count is present then the attribute
    srsDimension shall be present, too. The number of entries in the list
    is equal to the product of the dimensionality of the coordinate
    reference system (i.e. it is a derived value of the coordinate
    reference system definition) and the number of direct positions.
    """

    value: list[float] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
    srs_name: str | None = field(
        default=None,
        metadata={
            "name": "srsName",
            "type": "Attribute",
        },
    )
    srs_dimension: int | None = field(
        default=None,
        metadata={
            "name": "srsDimension",
            "type": "Attribute",
        },
    )
    axis_labels: list[str] = field(
        default_factory=list,
        metadata={
            "name": "axisLabels",
            "type": "Attribute",
            "tokens": True,
        },
    )
    uom_labels: list[str] = field(
        default_factory=list,
        metadata={
            "name": "uomLabels",
            "type": "Attribute",
            "tokens": True,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
