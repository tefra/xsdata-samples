from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTop10:
    class Meta:
        name = "CT_Top10"

    top: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    percent: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    val: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    filter_val: float | None = field(
        default=None,
        metadata={
            "name": "filterVal",
            "type": "Attribute",
        },
    )
