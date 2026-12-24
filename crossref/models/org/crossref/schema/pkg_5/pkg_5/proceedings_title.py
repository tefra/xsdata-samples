from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ProceedingsTitle:
    """
    The undifferentiated title of a conference proceeding.
    """

    class Meta:
        name = "proceedings_title"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 511,
        }
    )
