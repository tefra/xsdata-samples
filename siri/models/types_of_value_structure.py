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

    value_set: list[ValueSet] = field(
        default_factory=list,
        metadata={
            "name": "ValueSet",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    type_of_value: list[TypeOfValue] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfValue",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
