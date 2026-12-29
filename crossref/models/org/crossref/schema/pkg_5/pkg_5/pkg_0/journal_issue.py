from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.issue import Issue
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal_volume import (
    JournalVolume,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publication_date import (
    PublicationDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.special_numbering import (
    SpecialNumbering,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.titles import Titles

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class JournalIssue:
    """
    Container for metadata that defines a single issue of a journal.
    """

    class Meta:
        name = "journal_issue"
        namespace = "http://www.crossref.org/schema/5.5.0"

    contributors: Contributors | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    titles: Titles | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publication_date: list[PublicationDate] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 10,
        },
    )
    journal_volume: JournalVolume | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    issue: Issue | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    special_numbering: SpecialNumbering | None = field(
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
