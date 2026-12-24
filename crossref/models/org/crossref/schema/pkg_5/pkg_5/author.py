from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Author:
    """
    First author in a citation.
    """

    class Meta:
        name = "author"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()
