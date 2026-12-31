from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.line_direction_structure import LineDirectionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationNetworkFilterGroupLines:
    """
    :ivar line_direction: Filter the results to include only the given
        line. and direction
    """

    class Meta:
        global_type = False

    line_direction: list[LineDirectionStructure] = field(
        default_factory=list,
        metadata={
            "name": "LineDirection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
