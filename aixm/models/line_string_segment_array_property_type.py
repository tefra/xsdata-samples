from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.line_string_segment import LineStringSegment

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class LineStringSegmentArrayPropertyType:
    """
    gml:LineStringSegmentArrayPropertyType provides a container for line
    strings.
    """

    line_string_segment: list[LineStringSegment] = field(
        default_factory=list,
        metadata={
            "name": "LineStringSegment",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
