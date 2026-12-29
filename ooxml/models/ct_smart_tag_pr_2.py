from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_smart_tag_show import StSmartTagShow

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSmartTagPr2:
    class Meta:
        name = "CT_SmartTagPr"

    embed: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show: StSmartTagShow = field(
        default=StSmartTagShow.ALL,
        metadata={
            "type": "Attribute",
        },
    )
