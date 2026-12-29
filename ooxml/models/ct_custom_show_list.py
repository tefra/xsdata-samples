from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_show import CtCustomShow

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCustomShowList:
    class Meta:
        name = "CT_CustomShowList"

    cust_show: list[CtCustomShow] = field(
        default_factory=list,
        metadata={
            "name": "custShow",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
