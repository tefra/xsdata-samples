from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:schemas-microsoft-com:office:powerpoint"


@dataclass(kw_only=True)
class CtRel4:
    class Meta:
        name = "CT_Rel"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
