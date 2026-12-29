from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_transition_side_direction_type import (
    StTransitionSideDirectionType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSideDirectionTransition:
    class Meta:
        name = "CT_SideDirectionTransition"

    dir: StTransitionSideDirectionType = field(
        default=StTransitionSideDirectionType.L,
        metadata={
            "type": "Attribute",
        },
    )
