from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_name import (
    ArchiveName,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Archive:
    """
    Used to indicate the designated archiving organization(s) for an item.
    """

    class Meta:
        name = "archive"
        namespace = "http://www.crossref.org/schema/5.5.0"

    name: ArchiveName = field(
        metadata={
            "type": "Attribute",
        }
    )
