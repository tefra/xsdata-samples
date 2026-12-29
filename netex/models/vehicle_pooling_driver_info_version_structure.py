from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDateTime

from .driving_style_enumeration import DrivingStyleEnumeration
from .entity_in_version_structure import DataManagedObjectStructure
from .individual_traveller_ref import IndividualTravellerRef
from .multilingual_string import MultilingualString
from .reviews_rel_structure import ReviewsRelStructure
from .tractive_rolling_stock_item_ref import TractiveRollingStockItemRef
from .trailing_rolling_stock_item_ref import TrailingRollingStockItemRef
from .vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingDriverInfoVersionStructure(DataManagedObjectStructure):
    """
    Type for VEHICLE POOLING DRIVER INFO.

    Attributes:
        individual_traveller_ref:
        ranking: Mean rating for driver.
        last_trip_date: Date of last trip.
        comments_about: Comments on driver.
        travelling_with_pet: Whether driver has pet.
        driving_licence_verified: Whether driving licence has been
            verified.
        insurance_verified: Whether insurance has been verified.
        driving_style: Preferred style of driving.
        number_of_proposed_trips: Number of trips proposed
        number_of_travellers_carried: Number of travellers carried
        rolling_stock_item_ref_or_vehicle_ref:
        reviews: Reviews associated to the vehicle pooling driver. +v2.0
    """

    class Meta:
        name = "VehiclePoolingDriverInfo_VersionStructure"

    individual_traveller_ref: IndividualTravellerRef | None = field(
        default=None,
        metadata={
            "name": "IndividualTravellerRef",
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
    last_trip_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LastTripDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    comments_about: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "CommentsAbout",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travelling_with_pet: bool | None = field(
        default=None,
        metadata={
            "name": "TravellingWithPet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    driving_licence_verified: bool | None = field(
        default=None,
        metadata={
            "name": "DrivingLicenceVerified",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    insurance_verified: bool | None = field(
        default=None,
        metadata={
            "name": "InsuranceVerified",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    driving_style: DrivingStyleEnumeration | None = field(
        default=None,
        metadata={
            "name": "DrivingStyle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_proposed_trips: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfProposedTrips",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_travellers_carried: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfTravellersCarried",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rolling_stock_item_ref_or_vehicle_ref: (
        TrailingRollingStockItemRef
        | TractiveRollingStockItemRef
        | VehicleRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrailingRollingStockItemRef",
                    "type": TrailingRollingStockItemRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TractiveRollingStockItemRef",
                    "type": TractiveRollingStockItemRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleRef",
                    "type": VehicleRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    reviews: ReviewsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
