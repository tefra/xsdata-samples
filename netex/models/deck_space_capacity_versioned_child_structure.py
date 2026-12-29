from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .type_of_locatable_spot_enumeration import TypeOfLocatableSpotEnumeration
from .type_of_locatable_spot_ref import TypeOfLocatableSpotRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpaceCapacityVersionedChildStructure(VersionedChildStructure):
    """
    Type for a DECK SPACE CAPACITY.

    Attributes:
        name: Name of capacity,
        locatable_spot_type: Type of Locatable Spot for which this is
            the capacity.
        type_of_locatable_spot_ref:
        capacity: The total capacity for passengers or vehicles of the
            type.
    """

    class Meta:
        name = "DeckSpaceCapacity_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locatable_spot_type: TypeOfLocatableSpotEnumeration | None = field(
        default=None,
        metadata={
            "name": "LocatableSpotType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_locatable_spot_ref: TypeOfLocatableSpotRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfLocatableSpotRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    capacity: int | None = field(
        default=None,
        metadata={
            "name": "Capacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
