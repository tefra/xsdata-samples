from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.access_facility import AccessFacility
from siri.models.accommodation_facility import AccommodationFacility
from siri.models.assistance_facility import AssistanceFacility
from siri.models.fare_class_facility import FareClassFacility
from siri.models.hire_facility import HireFacility
from siri.models.luggage_facility import LuggageFacility
from siri.models.mobility_facility import MobilityFacility
from siri.models.nuisance_facility import NuisanceFacility
from siri.models.parking_facility import ParkingFacility
from siri.models.passenger_comms_facility import PassengerCommsFacility
from siri.models.passenger_information_facility import (
    PassengerInformationFacility,
)
from siri.models.refreshment_facility import RefreshmentFacility
from siri.models.reserved_space_facility import ReservedSpaceFacility
from siri.models.retail_facility import RetailFacility
from siri.models.sanitary_facility import SanitaryFacility
from siri.models.ticketing_facility import TicketingFacility

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AllFacilitiesFeatureStructure:
    """
    Description of the features of any of the available facilities.
    """

    access_facility: AccessFacility | None = field(
        default=None,
        metadata={
            "name": "AccessFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accommodation_facility: AccommodationFacility | None = field(
        default=None,
        metadata={
            "name": "AccommodationFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    assistance_facility: AssistanceFacility | None = field(
        default=None,
        metadata={
            "name": "AssistanceFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    fare_class_facility: FareClassFacility | None = field(
        default=None,
        metadata={
            "name": "FareClassFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    hire_facility: HireFacility | None = field(
        default=None,
        metadata={
            "name": "HireFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    luggage_facility: LuggageFacility | None = field(
        default=None,
        metadata={
            "name": "LuggageFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    mobility_facility: MobilityFacility | None = field(
        default=None,
        metadata={
            "name": "MobilityFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    nuisance_facility: NuisanceFacility | None = field(
        default=None,
        metadata={
            "name": "NuisanceFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    parking_facility: ParkingFacility | None = field(
        default=None,
        metadata={
            "name": "ParkingFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    passenger_comms_facility: PassengerCommsFacility | None = field(
        default=None,
        metadata={
            "name": "PassengerCommsFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    passenger_information_facility: PassengerInformationFacility | None = (
        field(
            default=None,
            metadata={
                "name": "PassengerInformationFacility",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    refreshment_facility: RefreshmentFacility | None = field(
        default=None,
        metadata={
            "name": "RefreshmentFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reserved_space_facility: ReservedSpaceFacility | None = field(
        default=None,
        metadata={
            "name": "ReservedSpaceFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    retail_facility: RetailFacility | None = field(
        default=None,
        metadata={
            "name": "RetailFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    sanitary_facility: SanitaryFacility | None = field(
        default=None,
        metadata={
            "name": "SanitaryFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    ticketing_facility: TicketingFacility | None = field(
        default=None,
        metadata={
            "name": "TicketingFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
