from __future__ import annotations

from dataclasses import dataclass, field

from .onboard_space_version_structure import OnboardSpaceVersionStructure
from .sensors_in_spot_rel_structure import SensorsInSpotRelStructure
from .spot_column_ref import SpotColumnRef
from .spot_row_ref import SpotRowRef
from .type_of_locatable_spot_enumeration import TypeOfLocatableSpotEnumeration
from .type_of_locatable_spot_ref import TypeOfLocatableSpotRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LocatableSpotVersionStructure(OnboardSpaceVersionStructure):
    """
    Type for a LOCATABLE SPOT.

    Attributes:
        locatable_spot_type: Type of Locatable Spot.
        type_of_locatable_spot_ref:
        spot_row_ref:
        spot_column_ref:
        sensors_in_spot: SPOT SENSORs in the LOCATABLE SPOT.
    """

    class Meta:
        name = "LocatableSpot_VersionStructure"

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
    spot_row_ref: SpotRowRef | None = field(
        default=None,
        metadata={
            "name": "SpotRowRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spot_column_ref: SpotColumnRef | None = field(
        default=None,
        metadata={
            "name": "SpotColumnRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sensors_in_spot: SensorsInSpotRelStructure | None = field(
        default=None,
        metadata={
            "name": "sensorsInSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
