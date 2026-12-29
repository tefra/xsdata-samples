from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.citation import (
    Citation,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class CitationList:
    """
    A list of articles, books, and other content cited by the item being
    registered.
    """

    class Meta:
        name = "citation_list"
        namespace = "http://www.crossref.org/schema/5.5.0"

    citation: list[Citation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
