from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Doi:
    """
    DOI for an entity being registered with Crossref.
    """

    class Meta:
        name = "doi"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 6,
            "max_length": 2048,
            "pattern": r"^(?:10\.[0-9]{4,9}/.{1,200})$",
        }
    )
