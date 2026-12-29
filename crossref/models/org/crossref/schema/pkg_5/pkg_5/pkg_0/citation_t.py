from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.article_title import (
    ArticleTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.author import Author
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.c_year import CYear
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.component_number import (
    ComponentNumber,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi import Doi
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.edition_number import (
    EditionNumber,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.elocation_id import (
    ElocationId,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.first_page import (
    FirstPage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.isbn import Isbn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.issn import Issn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.issue import Issue
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.journal_title import (
    JournalTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.series_title import (
    SeriesTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.standards_body import (
    StandardsBody,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_designator import (
    StdDesignator,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.unstructured_citation import (
    UnstructuredCitation,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.volume import Volume
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.volume_title import (
    VolumeTitle,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class CitationT:
    class Meta:
        name = "citation_t"

    issn: Issn | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    journal_title: JournalTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    author: Author | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    volume: Volume | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    issue: Issue | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    first_page: FirstPage | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    elocation_id: ElocationId | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    c_year: CYear | None = field(
        default=None,
        metadata={
            "name": "cYear",
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    doi: Doi | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    isbn: Isbn | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    series_title: SeriesTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    volume_title: VolumeTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    edition_number: EditionNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    component_number: ComponentNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    article_title: ArticleTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    std_designator: StdDesignator | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    standards_body: StandardsBody | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    unstructured_citation: UnstructuredCitation | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
