from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.mime_type_atts_mime_type import (
    MimeTypeAttsMimeType,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Format:
    """
    A narrative description of a component's file format and/or file
    extension.
    """

    class Meta:
        name = "format"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 0,
            "max_length": 130,
        }
    )
    mime_type: MimeTypeAttsMimeType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
