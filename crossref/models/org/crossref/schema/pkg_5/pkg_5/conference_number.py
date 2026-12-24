from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ConferenceNumber:
    """
    The number of a conference. conference_number should include only the
    number of the conference without any extra text.
    """

    class Meta:
        name = "conference_number"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 15,
        }
    )
