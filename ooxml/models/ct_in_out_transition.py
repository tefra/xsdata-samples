from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_transition_in_out_direction_type import (
    StTransitionInOutDirectionType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtInOutTransition:
    class Meta:
        name = "CT_InOutTransition"

    dir: StTransitionInOutDirectionType = field(
        default=StTransitionInOutDirectionType.OUT,
        metadata={
            "type": "Attribute",
        },
    )
