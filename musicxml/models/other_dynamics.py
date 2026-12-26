from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class OtherDynamics:
    class Meta:
        name = "other-dynamics"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
