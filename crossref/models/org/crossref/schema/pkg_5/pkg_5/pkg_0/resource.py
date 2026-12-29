from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.mime_type_atts_mime_type import (
    MimeTypeAttsMimeType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.resource_content_version import (
    ResourceContentVersion,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Resource:
    """
    The URI associated with a DOI.
    """

    class Meta:
        name = "resource"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 2048,
            "pattern": r"^(?:([hH][tT][tT][pP]|[hH][tT][tT][pP][sS]|[fF][tT][pP])://.*)$",
        }
    )
    mime_type: MimeTypeAttsMimeType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    content_version: ResourceContentVersion | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
