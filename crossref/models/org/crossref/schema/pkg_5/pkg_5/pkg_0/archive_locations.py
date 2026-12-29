from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive import (
    Archive,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ArchiveLocations:
    """
    Container element for archive information.
    """

    class Meta:
        name = "archive_locations"
        namespace = "http://www.crossref.org/schema/5.5.0"

    archive: list[Archive] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
