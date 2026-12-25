from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.gender_limitation_enumeration import GenderLimitationEnumeration
from netex.models.general_sign import GeneralSign
from netex.models.left_luggage_service import LeftLuggageService
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.local_services_rel_structure import LocalServicesRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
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
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2017, 2, 13, 15, 0, 0, 0, 0),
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
                                    'TODO',
                                ]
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
                            covered=CoveredEnumeration.OUTDOORS,
                            place_equipments=PlaceEquipmentsRelStructure(
                                choice=[
                                    PassengerInformationEquipment(
                                        id='NSR:PassengerInformationEquipment',
                                        version='any',
                                        passenger_information_facility_list=PassengerInformationFacilityList(
                                            value=[
                                                PassengerInformationFacilityEnumeration.NEXT_STOP_INDICATOR,
                                            ]
                                        )
                                    ),
                                    TicketingEquipment(
                                        id='NSR:TicketingEquipment:1',
                                        version='any',
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.RAIL,
                                            AllPublicTransportModesEnumeration.BUS,
                                        ],
                                        number_of_machines=0
                                    ),
                                    SanitaryEquipment(
                                        id='NSR:SanitaryEquipment:1',
                                        version='any',
                                        gender=GenderLimitationEnumeration.BOTH,
                                        sanitary_facility_list=SanitaryFacilityList(
                                            value=[
                                                SanitaryFacilityEnumeration.NONE,
                                            ]
                                        )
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
                                ]
                            ),
                            local_services=LocalServicesRelStructure(
                                local_service_ref_or_local_service_or_customer_service=[
                                    LeftLuggageService(
                                        id='leftluggageservice',
                                        version='any',
                                        locker_fee=True
                                    ),
                                ]
                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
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
                                        lighting=LightingEnumeration.WELL_LIT,
                                        public_code=PublicCodeStructure(
                                            value='2'
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                site_facility_sets=SiteFacilitySetsInFrameRelStructure(
                    site_facility_set=[
                        SiteFacilitySet(
                            id='sitefacilityset',
                            version='any',
                            passenger_information_equipment_list=[
                                PassengerInformationEquipmentEnumeration.INTERACTIVE_KIOSK,
                            ],
                            passenger_information_facility_list=PassengerInformationFacilityList(
                                value=[
                                    PassengerInformationFacilityEnumeration.PASSENGER_INFORMATION_DISPLAY,
                                    PassengerInformationFacilityEnumeration.NEXT_STOP_INDICATOR,
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
