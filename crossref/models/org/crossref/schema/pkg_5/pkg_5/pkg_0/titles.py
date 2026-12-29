from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.original_language_title import (
    OriginalLanguageTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.subtitle import (
    Subtitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.title import Title

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Titles:
    """
    A container for the title and original language title elements.
    """

    class Meta:
        name = "titles"
        namespace = "http://www.crossref.org/schema/5.5.0"

    title: Title = field(
        metadata={
            "type": "Element",
        }
    )
    subtitle: list[Subtitle] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 2,
        },
    )
    original_language_title: OriginalLanguageTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
