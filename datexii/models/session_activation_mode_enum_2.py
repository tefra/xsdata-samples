from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.session_activation_mode_enum_1 import (
    SessionActivationModeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SessionActivationModeEnum2:
    class Meta:
        name = "_SessionActivationModeEnum"

    value: SessionActivationModeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
