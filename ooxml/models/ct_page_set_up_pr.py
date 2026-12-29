from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPageSetUpPr:
    class Meta:
        name = "CT_PageSetUpPr"

    auto_page_breaks: bool = field(
        default=True,
        metadata={
            "name": "autoPageBreaks",
            "type": "Attribute",
        },
    )
    fit_to_page: bool = field(
        default=False,
        metadata={
            "name": "fitToPage",
            "type": "Attribute",
        },
    )
