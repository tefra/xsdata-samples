from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQueryTableField:
    class Meta:
        name = "CT_QueryTableField"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    data_bound: bool = field(
        default=True,
        metadata={
            "name": "dataBound",
            "type": "Attribute",
        },
    )
    row_numbers: bool = field(
        default=False,
        metadata={
            "name": "rowNumbers",
            "type": "Attribute",
        },
    )
    fill_formulas: bool = field(
        default=False,
        metadata={
            "name": "fillFormulas",
            "type": "Attribute",
        },
    )
    clipped: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    table_column_id: int = field(
        default=0,
        metadata={
            "name": "tableColumnId",
            "type": "Attribute",
        },
    )
