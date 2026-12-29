from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.component_list import (
    ComponentList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.content_item import (
    ContentItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publication_type_atts_publication_type import (
    PublicationTypeAttsPublicationType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.report_paper_metadata import (
    ReportPaperMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.report_paper_series_metadata import (
    ReportPaperSeriesMetadata,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ReportPaper:
    """
    report-paper is the top level element for deposit of metadata about one
    or more reports or working papers.
    """

    class Meta:
        name = "report-paper"
        namespace = "http://www.crossref.org/schema/5.5.0"

    report_paper_metadata: ReportPaperMetadata | None = field(
        default=None,
        metadata={
            "name": "report-paper_metadata",
            "type": "Element",
        },
    )
    report_paper_series_metadata: ReportPaperSeriesMetadata | None = field(
        default=None,
        metadata={
            "name": "report-paper_series_metadata",
            "type": "Element",
        },
    )
    content_item: list[ContentItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    component_list: ComponentList | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publication_type: PublicationTypeAttsPublicationType = field(
        default=PublicationTypeAttsPublicationType.FULL_TEXT,
        metadata={
            "type": "Attribute",
        },
    )
