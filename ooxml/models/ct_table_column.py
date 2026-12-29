from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_table_formula import CtTableFormula
from ooxml.models.ct_xml_column_pr import CtXmlColumnPr
from ooxml.models.st_totals_row_function import StTotalsRowFunction

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableColumn:
    class Meta:
        name = "CT_TableColumn"

    calculated_column_formula: CtTableFormula | None = field(
        default=None,
        metadata={
            "name": "calculatedColumnFormula",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    totals_row_formula: CtTableFormula | None = field(
        default=None,
        metadata={
            "name": "totalsRowFormula",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    xml_column_pr: CtXmlColumnPr | None = field(
        default=None,
        metadata={
            "name": "xmlColumnPr",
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
    unique_name: str | None = field(
        default=None,
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    totals_row_function: StTotalsRowFunction = field(
        default=StTotalsRowFunction.NONE,
        metadata={
            "name": "totalsRowFunction",
            "type": "Attribute",
        },
    )
    totals_row_label: str | None = field(
        default=None,
        metadata={
            "name": "totalsRowLabel",
            "type": "Attribute",
        },
    )
    query_table_field_id: int | None = field(
        default=None,
        metadata={
            "name": "queryTableFieldId",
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
