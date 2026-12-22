from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination_ref_structure import DestinationRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DestinationStructure:
    """
    Type for Information about a DESTINATION.

    :ivar destination_ref: Identifier of Destinatioin
    :ivar destination_name: Name of Destination
    """

    destination_ref: DestinationRefStructure = field(
        metadata={
            "name": "DestinationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    destination_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DestinationName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
