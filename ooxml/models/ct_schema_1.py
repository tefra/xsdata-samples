from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"


@dataclass(kw_only=True)
class CtSchema1:
    class Meta:
        name = "CT_Schema"

    uri: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
    manifest_location: str | None = field(
        default=None,
        metadata={
            "name": "manifestLocation",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
    schema_location: str | None = field(
        default=None,
        metadata={
            "name": "schemaLocation",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
    schema_language: str | None = field(
        default=None,
        metadata={
            "name": "schemaLanguage",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
