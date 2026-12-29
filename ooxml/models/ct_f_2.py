from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtF2:
    class Meta:
        name = "CT_F"

    eqn: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
