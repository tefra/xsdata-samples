from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal_article import (
    JournalArticle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal_issue import (
    JournalIssue,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal_metadata import (
    JournalMetadata,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Journal:
    """
    Container for all information about a single journal and the volumes,
    issues, and articles being registered within the journal.

    Within a journal instance you may register articles from a single
    issue, detailed in journal_issue. If you want to register items from
    more than one issue you must use multiple journal instances within your
    XML file.
    """

    class Meta:
        name = "journal"
        namespace = "http://www.crossref.org/schema/5.5.0"

    journal_metadata: JournalMetadata = field(
        metadata={
            "type": "Element",
        }
    )
    journal_issue: JournalIssue | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    journal_article: list[JournalArticle] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
