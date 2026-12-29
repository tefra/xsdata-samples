from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtInputCells:
    class Meta:
        name = "CT_InputCells"

    r: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    deleted: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    undone: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
