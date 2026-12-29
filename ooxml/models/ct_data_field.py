from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.st_data_consolidate_function import StDataConsolidateFunction
from ooxml.models.st_show_data_as import StShowDataAs

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataField:
    class Meta:
        name = "CT_DataField"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fld: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    subtotal: StDataConsolidateFunction = field(
        default=StDataConsolidateFunction.SUM,
        metadata={
            "type": "Attribute",
        },
    )
    show_data_as: StShowDataAs = field(
        default=StShowDataAs.NORMAL,
        metadata={
            "name": "showDataAs",
            "type": "Attribute",
        },
    )
    base_field: int = field(
        default=-1,
        metadata={
            "name": "baseField",
            "type": "Attribute",
        },
    )
    base_item: int = field(
        default=1048832,
        metadata={
            "name": "baseItem",
            "type": "Attribute",
        },
    )
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
