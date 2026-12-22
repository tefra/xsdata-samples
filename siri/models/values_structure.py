from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.type_of_value import TypeOfValue

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ValuesStructure:
    """
    Type for a list of TYPE OF VALUEs. (since SIRI 2.1).
    """

    type_of_value: list[TypeOfValue] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfValue",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
