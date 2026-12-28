from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.gov.nih.nlm.ncbi.jats1.article_meta import ArticleMeta
from crossref.models.gov.nih.nlm.ncbi.jats1.journal_meta import JournalMeta
from crossref.models.gov.nih.nlm.ncbi.jats1.notes import Notes

__NAMESPACE__ = "http://www.ncbi.nlm.nih.gov/JATS1"


@dataclass(kw_only=True)
class Front:
    """
    <div> <h3>Front Matter</h3> </div>.
    """

    class Meta:
        name = "front"
        namespace = "http://www.ncbi.nlm.nih.gov/JATS1"

    journal_meta: JournalMeta = field(
        metadata={
            "name": "journal-meta",
            "type": "Element",
        }
    )
    article_meta: ArticleMeta = field(
        metadata={
            "name": "article-meta",
            "type": "Element",
        }
    )
    notes: Notes | None = field(
        default=None,
        metadata={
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
