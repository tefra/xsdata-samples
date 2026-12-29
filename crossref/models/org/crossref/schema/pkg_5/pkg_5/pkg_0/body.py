from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.book import Book
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.conference import (
    Conference,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.database import (
    Database,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.dissertation import (
    Dissertation,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal import (
    Journal,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.peer_review import (
    PeerReview,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.pending_publication import (
    PendingPublication,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.posted_content import (
    PostedContent,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.report_paper import (
    ReportPaper,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.sa_component import (
    SaComponent,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.standard import (
    Standard,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Body:
    """
    Container for the main body of a DOI record submission.

    While it is possible to include records for multiple journals, books,
    conferences, or other types of content in a single submission, it is
    not possible to mix content types within a single DOI submission.
    """

    class Meta:
        name = "body"
        namespace = "http://www.crossref.org/schema/5.5.0"

    journal: list[Journal] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    book: list[Book] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    conference: list[Conference] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    sa_component: list[SaComponent] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    dissertation: list[Dissertation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    report_paper: list[ReportPaper] = field(
        default_factory=list,
        metadata={
            "name": "report-paper",
            "type": "Element",
        },
    )
    standard: list[Standard] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    database: list[Database] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    peer_review: list[PeerReview] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    pending_publication: list[PendingPublication] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    posted_content: list[PostedContent] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
