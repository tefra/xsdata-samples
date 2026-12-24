from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Suffix:
    """
    The suffix of an author name, e.g. junior, senior, III.
    """

    class Meta:
        name = "suffix"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 10,
        }
    )
