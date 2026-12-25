from netex.models.accommodation import Accommodation
from netex.models.accommodation_access_enumeration import AccommodationAccessEnumeration
from netex.models.accommodation_access_list import AccommodationAccessList
from netex.models.accommodation_facility import AccommodationFacility
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.accommodations_rel_structure import AccommodationsRelStructure
from netex.models.berth_facility import BerthFacility
from netex.models.berth_facility_enumeration import BerthFacilityEnumeration
from netex.models.boarding_permission import BoardingPermission
from netex.models.boarding_permission_enumeration import BoardingPermissionEnumeration
from netex.models.booking_process_enumeration import BookingProcessEnumeration
from netex.models.booking_process_facility_list import BookingProcessFacilityList
from netex.models.couchette_facility import CouchetteFacility
from netex.models.couchette_facility_list import CouchetteFacilityList
from netex.models.fare_class import FareClass
from netex.models.gender_limitation import GenderLimitation
from netex.models.gender_limitation_enumeration import GenderLimitationEnumeration
from netex.models.group_booking_facility import GroupBookingFacility
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.nuisance_facility_enumeration import NuisanceFacilityEnumeration
from netex.models.nuisance_facility_list import NuisanceFacilityList
from netex.models.onboard_stay import OnboardStay
from netex.models.onboard_stays_rel_structure import OnboardStaysRelStructure
from netex.models.passenger_comms_facility_enumeration import PassengerCommsFacilityEnumeration
from netex.models.passenger_comms_facility_list import PassengerCommsFacilityList
from netex.models.reservation_enumeration import ReservationEnumeration
from netex.models.sanitary_facility_enumeration import SanitaryFacilityEnumeration
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_reservation_facility_list import ServiceReservationFacilityList
from xsdata.models.datatype import XmlDuration


obj = ServiceFacilitySet(
    id='1',
    accommodation_access_list=AccommodationAccessList(
        value=[
            AccommodationAccessEnumeration.RESERVATION,
            AccommodationAccessEnumeration.STANDING,
            AccommodationAccessEnumeration.FREE_SEATING,
        ]
    ),
    accommodation_facility_list=AccommodationFacilityList(

    ),
    boarding_permission=BoardingPermission(
        value=BoardingPermissionEnumeration.NORMAL
    ),
    booking_process_facility_list=BookingProcessFacilityList(
        value=[
            BookingProcessEnumeration.BOOKABLE_MANUALLLY,
        ]
    ),
    couchette_facility_list=CouchetteFacilityList(

    ),
    group_booking_facility=GroupBookingFacility(

    ),
    luggage_carriage_facility_list=LuggageCarriageFacilityList(
        value=[
            LuggageCarriageEnumeration.BAGGAGE_STORAGE,
            LuggageCarriageEnumeration.CYCLES_ALLOWED_IN_CARRIAGE,
        ]
    ),
    service_reservation_facility_list=ServiceReservationFacilityList(
        value=[
            ReservationEnumeration.NO_GROUPS_ALLOWED,
            ReservationEnumeration.WHEELCHAIR_ONLY_RESERVATIONS,
        ]
    ),
    accommodations=AccommodationsRelStructure(
        accommodation_ref_or_accommodation=[
            Accommodation(
                id='1',
                name=MultilingualString(
                    content=[
                        'example',
                    ]
                ),
                fare_class=FareClass(

                ),
                accommodation_facility=AccommodationFacility(

                ),
                couchette_facility=CouchetteFacility(

                ),
                maximum_number_of_berths=10,
                berth_facility=BerthFacility(
                    value=BerthFacilityEnumeration.UPPER
                ),
                shower_facility=SanitaryFacilityEnumeration.NONE,
                toilet_facility=SanitaryFacilityEnumeration.NONE,
                gender_limitation=GenderLimitation(
                    value=GenderLimitationEnumeration.BOTH
                ),
                nuisance_facility_list=NuisanceFacilityList(
                    value=[
                        NuisanceFacilityEnumeration.MOBILE_PHONE_FREE_ZONE,
                        NuisanceFacilityEnumeration.SMOKING,
                    ]
                ),
                passenger_comms_facility_list=PassengerCommsFacilityList(
                    value=[
                        PassengerCommsFacilityEnumeration.INTERNET,
                        PassengerCommsFacilityEnumeration.POST_OFFICE,
                        PassengerCommsFacilityEnumeration.BUSINESS_SERVICES,
                    ]
                )
            ),
        ]
    ),
    onboard_stays=OnboardStaysRelStructure(
        onboard_stay=[
            OnboardStay(
                id='1',
                fare_class=FareClass(

                ),
                boarding_permission=BoardingPermission(
                    value=BoardingPermissionEnumeration.OVERNIGHT_STAY_ONBOARD_ALLOWED
                ),
                period=XmlDuration("P2D")
            ),
        ]
    )
)
