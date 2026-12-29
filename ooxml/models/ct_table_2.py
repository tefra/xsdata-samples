from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_sort_state import CtSortState
from ooxml.models.ct_table_columns import CtTableColumns
from ooxml.models.ct_table_style_info import CtTableStyleInfo
from ooxml.models.st_table_type import StTableType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTable2:
    class Meta:
        name = "CT_Table"

    auto_filter: CtAutoFilter | None = field(
        default=None,
        metadata={
            "name": "autoFilter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sort_state: CtSortState | None = field(
        default=None,
        metadata={
            "name": "sortState",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    table_columns: CtTableColumns = field(
        metadata={
            "name": "tableColumns",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    table_style_info: CtTableStyleInfo | None = field(
        default=None,
        metadata={
            "name": "tableStyleInfo",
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
    display_name: str = field(
        metadata={
            "name": "displayName",
            "type": "Attribute",
        }
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    table_type: StTableType = field(
        default=StTableType.WORKSHEET,
        metadata={
            "name": "tableType",
            "type": "Attribute",
        },
    )
    header_row_count: int = field(
        default=1,
        metadata={
            "name": "headerRowCount",
            "type": "Attribute",
        },
    )
    insert_row: bool = field(
        default=False,
        metadata={
            "name": "insertRow",
            "type": "Attribute",
        },
    )
    insert_row_shift: bool = field(
        default=False,
        metadata={
            "name": "insertRowShift",
            "type": "Attribute",
        },
    )
    totals_row_count: int = field(
        default=0,
        metadata={
            "name": "totalsRowCount",
            "type": "Attribute",
        },
    )
    totals_row_shown: bool = field(
        default=True,
        metadata={
            "name": "totalsRowShown",
            "type": "Attribute",
        },
    )
    published: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    header_row_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "headerRowDxfId",
            "type": "Attribute",
        },
    )
    data_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dataDxfId",
            "type": "Attribute",
        },
    )
    totals_row_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "totalsRowDxfId",
            "type": "Attribute",
        },
    )
    header_row_border_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "headerRowBorderDxfId",
            "type": "Attribute",
        },
    )
    table_border_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "tableBorderDxfId",
            "type": "Attribute",
        },
    )
    totals_row_border_dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "totalsRowBorderDxfId",
            "type": "Attribute",
        },
    )
    header_row_cell_style: str | None = field(
        default=None,
        metadata={
            "name": "headerRowCellStyle",
            "type": "Attribute",
        },
    )
    data_cell_style: str | None = field(
        default=None,
        metadata={
            "name": "dataCellStyle",
            "type": "Attribute",
        },
    )
    totals_row_cell_style: str | None = field(
        default=None,
        metadata={
            "name": "totalsRowCellStyle",
            "type": "Attribute",
        },
    )
    connection_id: int | None = field(
        default=None,
        metadata={
            "name": "connectionId",
            "type": "Attribute",
        },
    )
