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

    choice: (
        AccessFacility
        | AccommodationFacility
        | AssistanceFacility
        | FareClassFacility
        | HireFacility
        | LuggageFacility
        | MobilityFacility
        | NuisanceFacility
        | ParkingFacility
        | PassengerCommsFacility
        | PassengerInformationFacility
        | RefreshmentFacility
        | ReservedSpaceFacility
        | RetailFacility
        | SanitaryFacility
        | TicketingFacility
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AccessFacility",
                    "type": AccessFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AccommodationFacility",
                    "type": AccommodationFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AssistanceFacility",
                    "type": AssistanceFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FareClassFacility",
                    "type": FareClassFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "HireFacility",
                    "type": HireFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "LuggageFacility",
                    "type": LuggageFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "MobilityFacility",
                    "type": MobilityFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "NuisanceFacility",
                    "type": NuisanceFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ParkingFacility",
                    "type": ParkingFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "PassengerCommsFacility",
                    "type": PassengerCommsFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "PassengerInformationFacility",
                    "type": PassengerInformationFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "RefreshmentFacility",
                    "type": RefreshmentFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ReservedSpaceFacility",
                    "type": ReservedSpaceFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "RetailFacility",
                    "type": RetailFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SanitaryFacility",
                    "type": SanitaryFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TicketingFacility",
                    "type": TicketingFacility,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
