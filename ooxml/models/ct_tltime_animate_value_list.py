from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tltime_animate_value import CtTltimeAnimateValue

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltimeAnimateValueList:
    class Meta:
        name = "CT_TLTimeAnimateValueList"

    tav: list[CtTltimeAnimateValue] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
