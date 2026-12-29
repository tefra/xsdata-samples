from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbehaviorAttributeNameList:
    class Meta:
        name = "CT_TLBehaviorAttributeNameList"

    attr_name: list[str] = field(
        default_factory=list,
        metadata={
            "name": "attrName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
            "min_occurs": 1,
        },
    )
