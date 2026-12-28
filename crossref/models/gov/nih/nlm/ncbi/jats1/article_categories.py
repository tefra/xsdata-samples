from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.gov.nih.nlm.ncbi.jats1.abbrev import SubjGroup
from crossref.models.gov.nih.nlm.ncbi.jats1.series_text import SeriesText
from crossref.models.gov.nih.nlm.ncbi.jats1.series_title import SeriesTitle

__NAMESPACE__ = "http://www.ncbi.nlm.nih.gov/JATS1"


@dataclass(kw_only=True)
class ArticleCategories:
    """
    <div> <h3>Article Grouping Data</h3> </div>.
    """

    class Meta:
        name = "article-categories"
        namespace = "http://www.ncbi.nlm.nih.gov/JATS1"

    subj_group: list[SubjGroup] = field(
        default_factory=list,
        metadata={
            "name": "subj-group",
            "type": "Element",
        },
    )
    series_title: list[SeriesTitle] = field(
        default_factory=list,
        metadata={
            "name": "series-title",
            "type": "Element",
        },
    )
    series_text: list[SeriesText] = field(
        default_factory=list,
        metadata={
            "name": "series-text",
            "type": "Element",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    base: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
