from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.type_of_value import TypeOfValue
from siri.models.value_set import ValueSet

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TypesOfValueStructure:
    """
    Type for containment of VALUE SETs and/or TYPE OF VALUEs. (since SIRI
    2.1).
    """

    value_set_or_type_of_value: list[ValueSet | TypeOfValue] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ValueSet",
                    "type": ValueSet,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TypeOfValue",
                    "type": TypeOfValue,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
