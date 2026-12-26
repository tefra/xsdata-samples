from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.page_height import PageHeight
from musicxml.models.page_margins import PageMargins
from musicxml.models.page_width import PageWidth


@dataclass(kw_only=True)
class PageLayout:
    class Meta:
        name = "page-layout"

    page_height: PageHeight | None = field(
        default=None,
        metadata={
            "name": "page-height",
            "type": "Element",
        },
    )
    page_width: PageWidth | None = field(
        default=None,
        metadata={
            "name": "page-width",
            "type": "Element",
        },
    )
    page_margins: list[PageMargins] = field(
        default_factory=list,
        metadata={
            "name": "page-margins",
            "type": "Element",
            "max_occurs": 2,
        },
    )
