from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.part_group import PartGroup
from musicxml.models.score_part import ScorePart


@dataclass(kw_only=True)
class PartList:
    class Meta:
        name = "part-list"

    part_group_or_score_part: list[PartGroup | ScorePart] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "part-group",
                    "type": PartGroup,
                },
                {
                    "name": "score-part",
                    "type": ScorePart,
                },
            ),
            "min_occurs": 1,
        },
    )
