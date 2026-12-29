from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_sheet_name import CtExternalSheetName

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalSheetNames:
    class Meta:
        name = "CT_ExternalSheetNames"

    sheet_name: list[CtExternalSheetName] = field(
        default_factory=list,
        metadata={
            "name": "sheetName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
