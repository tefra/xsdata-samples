from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination_ref_structure import DestinationRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedDestinationStructure:
    """
    Type for DESTINATION and place name.

    :ivar destination_ref:
    :ivar place_name: Name of destination TOPOGRAPHIC PLACE. (Unbounded
        since SIRI 2.0)
    :ivar direction_ref: Direction in which destination lies. relatoive
        to currernt stop SIRI 2.0
    """

    destination_ref: DestinationRefStructure = field(
        metadata={
            "name": "DestinationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "PlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
