from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtServerFormat:
    class Meta:
        name = "CT_ServerFormat"

    culture: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    format: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
