from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class SeriesTitle:
    """
    Book series title in a citation.
    """

    class Meta:
        name = "series_title"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()
