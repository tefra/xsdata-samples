from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_2 import CtBackground2
from ooxml.models.ct_control_list import CtControlList
from ooxml.models.ct_customer_data_list import CtCustomerDataList
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_group_shape_3 import CtGroupShape3

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommonSlideData:
    class Meta:
        name = "CT_CommonSlideData"

    bg: CtBackground2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sp_tree: CtGroupShape3 = field(
        metadata={
            "name": "spTree",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    cust_data_lst: CtCustomerDataList | None = field(
        default=None,
        metadata={
            "name": "custDataLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    controls: CtControlList | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
