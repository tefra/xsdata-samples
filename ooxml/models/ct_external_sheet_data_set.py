from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_sheet_data import CtExternalSheetData

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalSheetDataSet:
    class Meta:
        name = "CT_ExternalSheetDataSet"

    sheet_data: list[CtExternalSheetData] = field(
        default_factory=list,
        metadata={
            "name": "sheetData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
