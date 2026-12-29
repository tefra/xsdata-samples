from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_index import CtIndex

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotAreaReference:
    class Meta:
        name = "CT_PivotAreaReference"

    x: list[CtIndex] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    field_value: int | None = field(
        default=None,
        metadata={
            "name": "field",
            "type": "Attribute",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    selected: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    by_position: bool = field(
        default=False,
        metadata={
            "name": "byPosition",
            "type": "Attribute",
        },
    )
    relative: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    default_subtotal: bool = field(
        default=False,
        metadata={
            "name": "defaultSubtotal",
            "type": "Attribute",
        },
    )
    sum_subtotal: bool = field(
        default=False,
        metadata={
            "name": "sumSubtotal",
            "type": "Attribute",
        },
    )
    count_asubtotal: bool = field(
        default=False,
        metadata={
            "name": "countASubtotal",
            "type": "Attribute",
        },
    )
    avg_subtotal: bool = field(
        default=False,
        metadata={
            "name": "avgSubtotal",
            "type": "Attribute",
        },
    )
    max_subtotal: bool = field(
        default=False,
        metadata={
            "name": "maxSubtotal",
            "type": "Attribute",
        },
    )
    min_subtotal: bool = field(
        default=False,
        metadata={
            "name": "minSubtotal",
            "type": "Attribute",
        },
    )
    product_subtotal: bool = field(
        default=False,
        metadata={
            "name": "productSubtotal",
            "type": "Attribute",
        },
    )
    count_subtotal: bool = field(
        default=False,
        metadata={
            "name": "countSubtotal",
            "type": "Attribute",
        },
    )
    std_dev_subtotal: bool = field(
        default=False,
        metadata={
            "name": "stdDevSubtotal",
            "type": "Attribute",
        },
    )
    std_dev_psubtotal: bool = field(
        default=False,
        metadata={
            "name": "stdDevPSubtotal",
            "type": "Attribute",
        },
    )
    var_subtotal: bool = field(
        default=False,
        metadata={
            "name": "varSubtotal",
            "type": "Attribute",
        },
    )
    var_psubtotal: bool = field(
        default=False,
        metadata={
            "name": "varPSubtotal",
            "type": "Attribute",
        },
    )
