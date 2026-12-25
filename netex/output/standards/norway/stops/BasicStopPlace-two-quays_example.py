from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_sign import GeneralSign
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.location_structure_2 import LocationStructure2
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_information_equipment_enumeration import PassengerInformationEquipmentEnumeration
from netex.models.place_equipments_rel_structure import PlaceEquipmentsRelStructure
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.sign_content_enumeration import SignContentEnumeration
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_set_ref import SiteFacilitySetRef
from netex.models.site_facility_sets_in_frame_rel_structure import SiteFacilitySetsInFrameRelStructure
from netex.models.site_facility_sets_rel_structure import SiteFacilitySetsRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.step_free_access import StepFreeAccess
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 4, 29, 12, 30, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='NSR:CompositeFrame:1',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:1',
                                version='any',
                                from_date=XmlDateTime(2017, 3, 8, 12, 12, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='NRS',
                            xmlns='NSR',
                            xmlns_url='http://www.rutebanken.org/ns/nsr'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='NSR:SiteFrame:1',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NSR:StopPlace:12345678',
                                        version='any',
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('10.824609'),
                                                latitude=Decimal('59.913915'),
                                                id='NSR:Location:1',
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
                                        place_equipments=PlaceEquipmentsRelStructure(
                                            choice=[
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
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:12345679',
                                                    version='any',
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('10.8244793'),
                                                            latitude=Decimal('59.9138612')
                                                        )
                                                    ),
                                                    lighting=LightingEnumeration.POORLY_LIT,
                                                    facilities=SiteFacilitySetsRelStructure(
                                                        site_facility_set_ref_or_site_facility_set=[
                                                            SiteFacilitySetRef(
                                                                value='',
                                                                ref='NSR:SiteFacilitySet:timetablePoster'
                                                            ),
                                                            SiteFacilitySetRef(
                                                                value='',
                                                                ref='NSR:SiteFacilitySet:fareInformation'
                                                            ),
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='Sør'
                                                    ),
                                                    compass_bearing=200.0
                                                ),
                                                Quay(
                                                    id='NSR:Quay:12345670',
                                                    version='any',
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('10.8247039'),
                                                            latitude=Decimal('59.9139819')
                                                        )
                                                    ),
                                                    lighting=LightingEnumeration.WELL_LIT,
                                                    facilities=SiteFacilitySetsRelStructure(
                                                        site_facility_set_ref_or_site_facility_set=[
                                                            SiteFacilitySetRef(
                                                                value='',
                                                                ref='NSR:SiteFacilitySet:timetablePoster'
                                                            ),
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='Nord'
                                                    ),
                                                    compass_bearing=20.0
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            site_facility_sets=SiteFacilitySetsInFrameRelStructure(
                                site_facility_set=[
                                    SiteFacilitySet(
                                        id='NSR:SiteFacilitySet:timetablePoster',
                                        version='any',
                                        passenger_information_equipment_list=[
                                            PassengerInformationEquipmentEnumeration.TIMETABLE_POSTER,
                                        ]
                                    ),
                                    SiteFacilitySet(
                                        id='NSR:SiteFacilitySet:lineNetworkPlan',
                                        version='any',
                                        passenger_information_equipment_list=[
                                            PassengerInformationEquipmentEnumeration.LINE_NETWORK_PLAN,
                                        ]
                                    ),
                                    SiteFacilitySet(
                                        id='NSR:SiteFacilitySet:realTimeDepartures',
                                        version='any',
                                        passenger_information_equipment_list=[
                                            PassengerInformationEquipmentEnumeration.REAL_TIME_DEPARTURES,
                                        ]
                                    ),
                                    SiteFacilitySet(
                                        id='NSR:SiteFacilitySet:fareInformation',
                                        version='any',
                                        passenger_information_equipment_list=[
                                            PassengerInformationEquipmentEnumeration.FARE_INFORMATION,
                                        ]
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
