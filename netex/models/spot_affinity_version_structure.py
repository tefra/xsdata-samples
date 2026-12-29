from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .locatable_spot_refs_rel_structure import LocatableSpotRefsRelStructure
from .multilingual_string import MultilingualString
from .spot_affinity_type_enumeration import SpotAffinityTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAffinityVersionStructure(DataManagedObjectStructure):
    """
    Type for a SPOT AFFINITY.

    Attributes:
        name: Name of SPOT AFFINITY..
        description: Description of SPOT AFFINITY.
        spot_affinity_type: Type of SPotAFfinity
        maximum_spots: Maximum number of spots in affinity
        members: Locatable SPOTs for element.
    """

    class Meta:
        name = "SpotAffinity_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_affinity_type: SpotAffinityTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "SpotAffinityType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_spots: int | None = field(
        default=None,
        metadata={
            "name": "MaximumSpots",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    members: LocatableSpotRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
