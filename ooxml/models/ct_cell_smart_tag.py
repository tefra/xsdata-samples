from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_smart_tag_pr import CtCellSmartTagPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellSmartTag:
    class Meta:
        name = "CT_CellSmartTag"

    cell_smart_tag_pr: list[CtCellSmartTagPr] = field(
        default_factory=list,
        metadata={
            "name": "cellSmartTagPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    type_value: int = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    deleted: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    xml_based: bool = field(
        default=False,
        metadata={
            "name": "xmlBased",
            "type": "Attribute",
        },
    )
