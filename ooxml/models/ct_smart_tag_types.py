from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_smart_tag_type_2 import CtSmartTagType2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSmartTagTypes:
    class Meta:
        name = "CT_SmartTagTypes"

    smart_tag_type: list[CtSmartTagType2] = field(
        default_factory=list,
        metadata={
            "name": "smartTagType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
