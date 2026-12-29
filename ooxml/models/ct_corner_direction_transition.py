from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_transition_corner_direction_type import (
    StTransitionCornerDirectionType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCornerDirectionTransition:
    class Meta:
        name = "CT_CornerDirectionTransition"

    dir: StTransitionCornerDirectionType = field(
        default=StTransitionCornerDirectionType.LU,
        metadata={
            "type": "Attribute",
        },
    )
