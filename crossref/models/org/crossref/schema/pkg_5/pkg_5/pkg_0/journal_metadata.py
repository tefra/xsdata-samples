from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.abbrev_title import (
    AbbrevTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.coden import Coden
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.full_title import (
    FullTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.issn import Issn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class JournalMetadata:
    """
    Container for metadata that defines a journal.
    """

    class Meta:
        name = "journal_metadata"
        namespace = "http://www.crossref.org/schema/5.5.0"

    full_title: list[FullTitle] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 10,
        },
    )
    abbrev_title: list[AbbrevTitle] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 10,
        },
    )
    issn: list[Issn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 6,
        },
    )
    coden: Coden | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    archive_locations: ArchiveLocations | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    doi_data: DoiData | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
