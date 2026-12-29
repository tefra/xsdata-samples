from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtShowInfoBrowse:
    class Meta:
        name = "CT_ShowInfoBrowse"

    show_scrollbar: bool = field(
        default=True,
        metadata={
            "name": "showScrollbar",
            "type": "Attribute",
        },
    )
