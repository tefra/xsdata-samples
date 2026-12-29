from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tab_stop import CtTabStop

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTabs:
    class Meta:
        name = "CT_Tabs"

    tab: list[CtTabStop] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
