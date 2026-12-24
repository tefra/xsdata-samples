from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.probability_of_occurrence_enum_1 import (
    ProbabilityOfOccurrenceEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ProbabilityOfOccurrenceEnum2:
    class Meta:
        name = "_ProbabilityOfOccurrenceEnum"

    value: ProbabilityOfOccurrenceEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
