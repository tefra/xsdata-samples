from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_binding_2 import CtDataBinding2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMap:
    class Meta:
        name = "CT_Map"

    data_binding: CtDataBinding2 | None = field(
        default=None,
        metadata={
            "name": "DataBinding",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "name": "ID",
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "name": "Name",
            "type": "Attribute",
        }
    )
    root_element: str = field(
        metadata={
            "name": "RootElement",
            "type": "Attribute",
        }
    )
    schema_id: str = field(
        metadata={
            "name": "SchemaID",
            "type": "Attribute",
        }
    )
    show_import_export_validation_errors: bool = field(
        metadata={
            "name": "ShowImportExportValidationErrors",
            "type": "Attribute",
        }
    )
    auto_fit: bool = field(
        metadata={
            "name": "AutoFit",
            "type": "Attribute",
        }
    )
    append: bool = field(
        metadata={
            "name": "Append",
            "type": "Attribute",
        }
    )
    preserve_sort_aflayout: bool = field(
        metadata={
            "name": "PreserveSortAFLayout",
            "type": "Attribute",
        }
    )
    preserve_format: bool = field(
        metadata={
            "name": "PreserveFormat",
            "type": "Attribute",
        }
    )
