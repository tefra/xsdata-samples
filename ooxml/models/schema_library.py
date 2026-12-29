from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_schema_library import CtSchemaLibrary

__NAMESPACE__ = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"


@dataclass(kw_only=True)
class SchemaLibrary(CtSchemaLibrary):
    class Meta:
        name = "schemaLibrary"
        namespace = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"
