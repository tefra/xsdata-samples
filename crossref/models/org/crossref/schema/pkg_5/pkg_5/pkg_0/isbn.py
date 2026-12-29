from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.media_type_atts_media_type import (
    MediaTypeAttsMediaType,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Isbn:
    """
    The ISBN assigned to an entity.
    """

    class Meta:
        name = "isbn"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 10,
            "max_length": 17,
            "pattern": r"^(?:(97(8|9)-)?\d[\d \-]+[\dX])$",
        }
    )
    media_type: MediaTypeAttsMediaType = field(
        default=MediaTypeAttsMediaType.PRINT,
        metadata={
            "type": "Attribute",
        },
    )
