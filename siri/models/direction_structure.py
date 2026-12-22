from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DirectionStructure:
    """
    Type for DIRECTION.

    :ivar direction_ref: Identifier of DIRECTION,
    :ivar direction_name: Description of DIRECTION. (Unbounded since
        SIRI 2.0)
    """

    direction_ref: DirectionRefStructure = field(
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DirectionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
