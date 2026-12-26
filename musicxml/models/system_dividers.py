from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.left_divider import LeftDivider
from musicxml.models.right_divider import RightDivider


@dataclass(kw_only=True)
class SystemDividers:
    class Meta:
        name = "system-dividers"

    left_divider: LeftDivider = field(
        metadata={
            "name": "left-divider",
            "type": "Element",
        }
    )
    right_divider: RightDivider = field(
        metadata={
            "name": "right-divider",
            "type": "Element",
        }
    )
