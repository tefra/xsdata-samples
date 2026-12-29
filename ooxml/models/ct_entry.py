from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtEntry:
    class Meta:
        name = "CT_Entry"

    new: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    old: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
