from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tltime_condition import CtTltimeCondition

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltimeConditionList:
    class Meta:
        name = "CT_TLTimeConditionList"

    cond: list[CtTltimeCondition] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
            "min_occurs": 1,
        },
    )
