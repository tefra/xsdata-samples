from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_distributor_item_structure import (
    AbstractDistributorItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StoppingPositionChangedDepartureStructure(
    AbstractDistributorItemStructure
):
    """
    Type for Change to a Distributor stop position.

    :ivar change_note: Description of the revised stopping position of
        the Distributor (fetcher) in the connection zone. (Unbounded
        since SIRI 2.0)
    :ivar new_location: New location from which Distributor will leave.
    :ivar extensions:
    """

    change_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ChangeNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    new_location: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "NewLocation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
