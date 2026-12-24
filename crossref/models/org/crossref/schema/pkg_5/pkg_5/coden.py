from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Coden:
    """
    The coden assigned to a journal or conference proceedings.
    """

    class Meta:
        name = "coden"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 6,
        }
    )
