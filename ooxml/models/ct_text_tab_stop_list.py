from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_tab_stop import CtTextTabStop

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextTabStopList:
    class Meta:
        name = "CT_TextTabStopList"

    tab: list[CtTextTabStop] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "max_occurs": 32,
        },
    )
