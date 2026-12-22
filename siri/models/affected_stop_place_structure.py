from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_line_structure import AffectedLineStructure
from siri.models.affected_stop_place_without_line_structure import (
    AffectedStopPlaceWithoutLineStructure,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPlaceStructure(AffectedStopPlaceWithoutLineStructure):
    """
    Type for information about the STOP PLACEs affected by an SITUATION.

    :ivar lines: Used to restrict STOP PLACEs to some lines.
    :ivar extensions:
    """

    lines: AffectedStopPlaceStructure.Lines | None = field(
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
        affected_line: list[AffectedLineStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedLine",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
