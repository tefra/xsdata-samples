from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.first_page import (
    FirstPage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.last_page import (
    LastPage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.other_pages import (
    OtherPages,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Pages:
    """
    The container for information about page ranges.
    """

    class Meta:
        name = "pages"
        namespace = "http://www.crossref.org/schema/5.5.0"

    first_page: FirstPage = field(
        metadata={
            "type": "Element",
        }
    )
    last_page: LastPage | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    other_pages: OtherPages | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
