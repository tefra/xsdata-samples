from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSchema2:
    class Meta:
        name = "CT_Schema"

    id: str = field(
        metadata={
            "name": "ID",
            "type": "Attribute",
        }
    )
    schema_ref: str | None = field(
        default=None,
        metadata={
            "name": "SchemaRef",
            "type": "Attribute",
        },
    )
    namespace: str | None = field(
        default=None,
        metadata={
            "name": "Namespace",
            "type": "Attribute",
        },
    )
    schema_language: str | None = field(
        default=None,
        metadata={
            "name": "SchemaLanguage",
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )
