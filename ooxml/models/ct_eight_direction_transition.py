from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_transition_eight_direction_type import (
    StTransitionEightDirectionType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtEightDirectionTransition:
    class Meta:
        name = "CT_EightDirectionTransition"

    dir: StTransitionEightDirectionType = field(
        default=StTransitionEightDirectionType.L,
        metadata={
            "type": "Attribute",
        },
    )
