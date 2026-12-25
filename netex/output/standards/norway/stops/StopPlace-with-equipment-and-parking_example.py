from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.cycle_storage_enumeration import CycleStorageEnumeration
from netex.models.cycle_storage_equipment import CycleStorageEquipment
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.gender_limitation_enumeration import GenderLimitationEnumeration
from netex.models.general_sign import GeneralSign
from netex.models.left_luggage_service import LeftLuggageService
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.local_services_rel_structure import LocalServicesRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.luggage_locker_facility_enumeration import LuggageLockerFacilityEnumeration
from netex.models.luggage_locker_facility_list import LuggageLockerFacilityList
from netex.models.luggage_service import LuggageService
from netex.models.luggage_service_facility_enumeration import LuggageServiceFacilityEnumeration
from netex.models.luggage_service_facility_list import LuggageServiceFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.parking import Parking
from netex.models.parking_facility_enumeration import ParkingFacilityEnumeration
from netex.models.parking_facility_list import ParkingFacilityList
from netex.models.parking_properties import ParkingProperties
from netex.models.parking_properties_rel_structure import ParkingPropertiesRelStructure
from netex.models.parking_reservation_enumeration import ParkingReservationEnumeration
from netex.models.parking_type_enumeration import ParkingTypeEnumeration
from netex.models.parking_user_enumeration import ParkingUserEnumeration
from netex.models.parking_vehicle_enumeration import ParkingVehicleEnumeration
from netex.models.parkings_in_frame_rel_structure import ParkingsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_information_equipment import PassengerInformationEquipment
from netex.models.passenger_information_equipment_enumeration import PassengerInformationEquipmentEnumeration
from netex.models.passenger_information_facility_enumeration import PassengerInformationFacilityEnumeration
from netex.models.passenger_information_facility_list import PassengerInformationFacilityList
from netex.models.place_equipments_rel_structure import PlaceEquipmentsRelStructure
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.sanitary_equipment import SanitaryEquipment
from netex.models.sanitary_facility_enumeration import SanitaryFacilityEnumeration
from netex.models.sanitary_facility_list import SanitaryFacilityList
from netex.models.shelter_equipment import ShelterEquipment
from netex.models.sign_content_enumeration import SignContentEnumeration
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_sets_in_frame_rel_structure import SiteFacilitySetsInFrameRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.step_free_access import StepFreeAccess
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.ticketing_equipment import TicketingEquipment
from netex.models.waiting_room_equipment import WaitingRoomEquipment
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2017, 4, 4, 14, 14, 14, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            SiteFrame(
                id='NSR:SiteFrame:1',
                version='any',
                stop_places=StopPlacesInFrameRelStructure(
                    stop_place=[
                        StopPlace(
                            id='NSR:StopPlace:10000000',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Sample-stop',
                                ]
                            ),
                            covered=CoveredEnumeration.INDOORS,
                            place_equipments=PlaceEquipmentsRelStructure(
                                choice=[
                                    TicketingEquipment(
                                        id='RUT:TicketingEquipment:1',
                                        version='any',
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                            AllPublicTransportModesEnumeration.TRAM,
                                            AllPublicTransportModesEnumeration.METRO,
                                        ],
                                        number_of_machines=2
                                    ),
                                    TicketingEquipment(
                                        id='ENT:TicketingEquipment:2',
                                        version='any',
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.RAIL,
                                        ],
                                        number_of_machines=1
                                    ),
                                    WaitingRoomEquipment(
                                        id='NSR:WaitingRoomEquipment:1',
                                        version='any',
                                        seats=7,
                                        step_free=True,
                                        heated=False
                                    ),
                                    SanitaryEquipment(
                                        id='NSR:SanitaryEquipment:1',
                                        version='any',
                                        gender=GenderLimitationEnumeration.BOTH,
                                        sanitary_facility_list=SanitaryFacilityList(
                                            value=[
                                                SanitaryFacilityEnumeration.TOILET,
                                                SanitaryFacilityEnumeration.WHEELCHAIR_ACCESS_TOILET,
                                            ]
                                        )
                                    ),
                                    CycleStorageEquipment(
                                        id='NSR:CycleEquipment:1',
                                        version='any',
                                        number_of_spaces=15,
                                        cycle_storage_type=CycleStorageEnumeration.RACKS
                                    ),
                                    GeneralSign(
                                        id='NSR:GeneralSign:1',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='512'
                                                ),
                                            ]
                                        ),
                                        sign_content_type=SignContentEnumeration.TRANSPORT_MODE
                                    ),
                                    PassengerInformationEquipment(
                                        id='RUT:PassengerInformationEquipment:1',
                                        version='any'
                                    ),
                                ]
                            ),
                            local_services=LocalServicesRelStructure(
                                local_service_ref_or_local_service_or_customer_service=[
                                    LuggageService(
                                        id='NSR:LuggageService:1',
                                        version='any',
                                        luggage_trolleys=True,
                                        free_to_use=True
                                    ),
                                    LeftLuggageService(
                                        id='NSR:LeftLuggageService:1',
                                        version='any',
                                        locker_fee=True
                                    ),
                                ]
                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            stop_place_type=StopTypeEnumeration.BUS_STATION,
                            quays=QuaysRelStructure(
                                taxi_stand_ref_or_quay_ref_or_quay=[
                                    Quay(
                                        id='NSR:Quay:11111111',
                                        version='any',
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('11.034508'),
                                                latitude=Decimal('59.931081'),
                                                srs_name='WGS84'
                                            )
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NSR:AccessibilityAssessment:1',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='NSR:AccessibilityAssessment:1',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    step_free_access=StepFreeAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        lighting=LightingEnumeration.WELL_LIT,
                                        place_equipments=PlaceEquipmentsRelStructure(
                                            choice=[
                                                ShelterEquipment(
                                                    id='NSR:ShelterEquipment:1',
                                                    version='any',
                                                    seats=2,
                                                    step_free=True,
                                                    enclosed=True
                                                ),
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='2'
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                parkings=ParkingsInFrameRelStructure(
                    parking_dummy=[
                        Parking(
                            id='NSR:Parking:1',
                            version='any',
                            parking_type=ParkingTypeEnumeration.PARK_AND_RIDE,
                            parking_vehicle_types=[
                                ParkingVehicleEnumeration.CAR,
                                ParkingVehicleEnumeration.MOTORCYCLE,
                            ],
                            principal_capacity=100,
                            total_capacity=125,
                            overnight_parking_permitted=True,
                            recharging_available=True,
                            parking_reservation=ParkingReservationEnumeration.RESERVATION_ALLOWED,
                            parking_properties=ParkingPropertiesRelStructure(
                                parking_properties=[
                                    ParkingProperties(
                                        id='NSR:Parking:1@all',
                                        version='any',
                                        parking_user_types=[
                                            ParkingUserEnumeration.ALL,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        Parking(
                            id='NSR:Parking:2',
                            version='any',
                            parking_vehicle_types=[
                                ParkingVehicleEnumeration.PEDAL_CYCLE,
                            ],
                            principal_capacity=20,
                            total_capacity=20,
                            overnight_parking_permitted=True,
                            recharging_available=False,
                            parking_reservation=ParkingReservationEnumeration.NO_RESERVATIONS
                        ),
                    ]
                ),
                site_facility_sets=SiteFacilitySetsInFrameRelStructure(
                    site_facility_set=[
                        SiteFacilitySet(
                            id='NSR:SiteFacilitySet:2',
                            version='any',
                            passenger_information_equipment_list=[
                                PassengerInformationEquipmentEnumeration.INTERACTIVE_KIOSK,
                            ],
                            passenger_information_facility_list=PassengerInformationFacilityList(
                                value=[
                                    PassengerInformationFacilityEnumeration.PASSENGER_INFORMATION_DISPLAY,
                                    PassengerInformationFacilityEnumeration.NEXT_STOP_INDICATOR,
                                ]
                            ),
                            luggage_locker_facility_list=LuggageLockerFacilityList(
                                value=[
                                    LuggageLockerFacilityEnumeration.LOCKERS,
                                    LuggageLockerFacilityEnumeration.BIKE_RACK,
                                ]
                            ),
                            luggage_service_facility_list=LuggageServiceFacilityList(
                                value=[
                                    LuggageServiceFacilityEnumeration.LEFT_LUGGAGE,
                                ]
                            ),
                            parking_facility_list=ParkingFacilityList(
                                value=[
                                    ParkingFacilityEnumeration.PARK_AND_RIDE_PARK,
                                    ParkingFacilityEnumeration.CAR_PARK,
                                    ParkingFacilityEnumeration.CYCLE_PARK,
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    ),
    version='1.04:NO-NeTEx-stops:1.0'
)
