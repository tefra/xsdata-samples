from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFilter:
    class Meta:
        name = "CT_Filter"

    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
