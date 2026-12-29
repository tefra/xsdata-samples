from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_defined_names import CtExternalDefinedNames
from ooxml.models.ct_external_sheet_data_set import CtExternalSheetDataSet
from ooxml.models.ct_external_sheet_names import CtExternalSheetNames

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalBook:
    class Meta:
        name = "CT_ExternalBook"

    sheet_names: CtExternalSheetNames | None = field(
        default=None,
        metadata={
            "name": "sheetNames",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    defined_names: CtExternalDefinedNames | None = field(
        default=None,
        metadata={
            "name": "definedNames",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheet_data_set: CtExternalSheetDataSet | None = field(
        default=None,
        metadata={
            "name": "sheetDataSet",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
