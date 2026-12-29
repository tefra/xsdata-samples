from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_schema_1 import CtSchema1

__NAMESPACE__ = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"


@dataclass(kw_only=True)
class CtSchemaLibrary:
    class Meta:
        name = "CT_SchemaLibrary"

    schema: list[CtSchema1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
