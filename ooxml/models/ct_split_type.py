from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_split_type import StSplitType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSplitType:
    class Meta:
        name = "CT_SplitType"

    val: StSplitType = field(
        default=StSplitType.AUTO,
        metadata={
            "type": "Attribute",
        },
    )
