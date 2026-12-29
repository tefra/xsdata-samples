from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_attr import CtAttr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSmartTagPr1:
    class Meta:
        name = "CT_SmartTagPr"

    attr: list[CtAttr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
