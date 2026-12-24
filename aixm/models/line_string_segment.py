from __future__ import annotations

from dataclasses import dataclass

from aixm.models.line_string_segment_type import LineStringSegmentType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class LineStringSegment(LineStringSegmentType):
    """
    A LineStringSegment is a curve segment that is defined by two or more
    control points including the start and end point, with linear
    interpolation between them.

    The content model follows the general pattern for the encoding of curve
    segments.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
