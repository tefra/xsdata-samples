from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.line_ref_structure import LineRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LineDirectionStructure:
    """
    Type for LINEand DIRECTION.

    :ivar line_ref: Line Reference.
    :ivar direction_ref: Direction Reference.
    """

    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
