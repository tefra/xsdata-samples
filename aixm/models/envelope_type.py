from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.coordinates import Coordinates
from aixm.models.direct_position_type import DirectPositionType
from aixm.models.pos import Pos

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EnvelopeType:
    choice: list[
        EnvelopeType.LowerCorner | EnvelopeType.UpperCorner | Pos | Coordinates
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "lowerCorner",
                    "type": ForwardRef("EnvelopeType.LowerCorner"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "upperCorner",
                    "type": ForwardRef("EnvelopeType.UpperCorner"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "pos",
                    "type": Pos,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "max_occurs": 2,
                },
                {
                    "name": "coordinates",
                    "type": Coordinates,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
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

    @dataclass(kw_only=True)
    class LowerCorner(DirectPositionType):
        pass

    @dataclass(kw_only=True)
    class UpperCorner(DirectPositionType):
        pass
