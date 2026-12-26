from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.left_margin import LeftMargin
from musicxml.models.right_margin import RightMargin


@dataclass(kw_only=True)
class SystemMargins:
    class Meta:
        name = "system-margins"

    left_margin: LeftMargin = field(
        metadata={
            "name": "left-margin",
            "type": "Element",
        }
    )
    right_margin: RightMargin = field(
        metadata={
            "name": "right-margin",
            "type": "Element",
        }
    )
