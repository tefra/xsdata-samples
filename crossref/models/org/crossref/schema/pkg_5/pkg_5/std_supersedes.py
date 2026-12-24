from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class StdSupersedes:
    """
    Designator for standard being replaced by the standard being deposited.
    """

    class Meta:
        name = "std_supersedes"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 2,
            "max_length": 150,
        }
    )
