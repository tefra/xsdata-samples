from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class CYear:
    """
    Year of publication in citation.
    """

    class Meta:
        name = "cYear"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()
