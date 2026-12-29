from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_customer_data import CtCustomerData
from ooxml.models.ct_tags_data import CtTagsData

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCustomerDataList:
    class Meta:
        name = "CT_CustomerDataList"

    cust_data: list[CtCustomerData] = field(
        default_factory=list,
        metadata={
            "name": "custData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    tags: CtTagsData | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
