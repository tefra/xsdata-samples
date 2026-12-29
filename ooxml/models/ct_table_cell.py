from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_table_cell_properties import CtTableCellProperties
from ooxml.models.ct_text_body import CtTextBody

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableCell:
    class Meta:
        name = "CT_TableCell"

    tx_body: CtTextBody | None = field(
        default=None,
        metadata={
            "name": "txBody",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tc_pr: CtTableCellProperties | None = field(
        default=None,
        metadata={
            "name": "tcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    row_span: int = field(
        default=1,
        metadata={
            "name": "rowSpan",
            "type": "Attribute",
        },
    )
    grid_span: int = field(
        default=1,
        metadata={
            "name": "gridSpan",
            "type": "Attribute",
        },
    )
    h_merge: bool = field(
        default=False,
        metadata={
            "name": "hMerge",
            "type": "Attribute",
        },
    )
    v_merge: bool = field(
        default=False,
        metadata={
            "name": "vMerge",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
