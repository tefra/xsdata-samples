from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_line_without_stop_structure import (
    AffectedLineWithoutStopStructure,
)
from siri.models.affected_stop_point_without_line_structure import (
    AffectedStopPointWithoutLineStructure,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPointStructure(AffectedStopPointWithoutLineStructure):
    """
    Type for an SCHEDULED STOP POINT affected by a SITUATION.

    :ivar lines: Used to restrict stop points to some lines.
    :ivar extensions:
    """

    lines: AffectedStopPointStructure.Lines | None = field(
        default=None,
        metadata={
            "name": "Lines",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class Lines:
        affected_line: list[AffectedLineWithoutStopStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedLine",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
