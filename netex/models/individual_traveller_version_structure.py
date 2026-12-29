from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .customer_ref import CustomerRef
from .entity_in_version_structure import DataManagedObjectStructure
from .gender_enumeration import GenderEnumeration
from .individual_passenger_infos_rel_structure import (
    IndividualPassengerInfosRelStructure,
)
from .multilingual_string import MultilingualString
from .vehicle_pooling_driver_infos_rel_structure import (
    VehiclePoolingDriverInfosRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class IndividualTravellerVersionStructure(DataManagedObjectStructure):
    """
    Type for INDIVIDUAL TRAVELLER.

    Attributes:
        name: Name of Traveller
        customer_ref:
        identity_verified: Whether the traveller's identify has been
            verified.
        ranking: Mean rating for traveller
        gender: Gender of traveller.
        talkative: Whether traveller likes to talk.
        smoker: Whether traveller likes to talk.
        languages: Languages spoken
        vehicle_pooling_driver_infos: VEHICLE POOLING DRIVER INFO for
            traveller.
        individual_passenger_infos: INDIVIDUAL PASSENGER INFO for
            traveller.
    """

    class Meta:
        name = "IndividualTraveller_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_ref: CustomerRef | None = field(
        default=None,
        metadata={
            "name": "CustomerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    identity_verified: bool | None = field(
        default=None,
        metadata={
            "name": "IdentityVerified",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ranking: Decimal | None = field(
        default=None,
        metadata={
            "name": "Ranking",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_inclusive": Decimal("1.0"),
            "max_inclusive": Decimal("5.0"),
        },
    )
    gender: GenderEnumeration | None = field(
        default=None,
        metadata={
            "name": "Gender",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    talkative: bool | None = field(
        default=None,
        metadata={
            "name": "Talkative",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    smoker: bool | None = field(
        default=None,
        metadata={
            "name": "Smoker",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    languages: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "Languages",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    vehicle_pooling_driver_infos: (
        VehiclePoolingDriverInfosRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehiclePoolingDriverInfos",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    individual_passenger_infos: IndividualPassengerInfosRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "individualPassengerInfos",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
