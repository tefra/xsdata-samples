from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_direction_3 import StDirection3
from ooxml.models.st_transition_in_out_direction_type import (
    StTransitionInOutDirectionType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSplitTransition:
    class Meta:
        name = "CT_SplitTransition"

    orient: StDirection3 = field(
        default=StDirection3.HORZ,
        metadata={
            "type": "Attribute",
        },
    )
    dir: StTransitionInOutDirectionType = field(
        default=StTransitionInOutDirectionType.OUT,
        metadata={
            "type": "Attribute",
        },
    )
