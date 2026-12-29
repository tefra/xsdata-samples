from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOutlinePr:
    class Meta:
        name = "CT_OutlinePr"

    apply_styles: bool = field(
        default=False,
        metadata={
            "name": "applyStyles",
            "type": "Attribute",
        },
    )
    summary_below: bool = field(
        default=True,
        metadata={
            "name": "summaryBelow",
            "type": "Attribute",
        },
    )
    summary_right: bool = field(
        default=True,
        metadata={
            "name": "summaryRight",
            "type": "Attribute",
        },
    )
    show_outline_symbols: bool = field(
        default=True,
        metadata={
            "name": "showOutlineSymbols",
            "type": "Attribute",
        },
    )
