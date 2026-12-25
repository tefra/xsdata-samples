from decimal import Decimal
from netex.models.access_mode_enumeration import AccessModeEnumeration
from netex.models.access_space import AccessSpace
from netex.models.access_space_type_enumeration import AccessSpaceTypeEnumeration
from netex.models.access_spaces_rel_structure import AccessSpacesRelStructure
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_assessment_versioned_child_structure import AccessibilityAssessmentVersionedChildStructure
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.air_submode import AirSubmode
from netex.models.air_submode_enumeration import AirSubmodeEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.audible_signals_available import AudibleSignalsAvailable
from netex.models.contact_structure import ContactStructure
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.cycle_storage_enumeration import CycleStorageEnumeration
from netex.models.cycle_storage_equipment import CycleStorageEquipment
from netex.models.encumbrance_enumeration import EncumbranceEnumeration
from netex.models.entrance_enumeration import EntranceEnumeration
from netex.models.equipment_place import EquipmentPlace
from netex.models.equipment_places_rel_structure import EquipmentPlacesRelStructure
from netex.models.equipments_rel_structure import EquipmentsRelStructure
from netex.models.escalator_free_access import EscalatorFreeAccess
from netex.models.explicit_equipments_rel_structure import ExplicitEquipmentsRelStructure
from netex.models.gated_enumeration import GatedEnumeration
from netex.models.level import Level
from netex.models.level_ref import LevelRef
from netex.models.levels_rel_structure import LevelsRelStructure
from netex.models.lift_free_access import LiftFreeAccess
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.local_services_rel_structure import LocalServicesRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.medical_need_enumeration import MedicalNeedEnumeration
from netex.models.meeting_point_enumeration import MeetingPointEnumeration
from netex.models.meeting_point_service import MeetingPointService
from netex.models.multilingual_string import MultilingualString
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_derived_view_structure import OrganisationDerivedViewStructure
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.place_equipments_rel_structure import PlaceEquipmentsRelStructure
from netex.models.place_lighting import PlaceLighting
from netex.models.pos import Pos
from netex.models.public_use_enumeration import PublicUseEnumeration
from netex.models.quay_ref import QuayRef
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.queue_management_enumeration import QueueManagementEnumeration
from netex.models.rough_surface import RoughSurface
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.step_free_access import StepFreeAccess
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_place_entrance_ref import StopPlaceEntranceRef
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.suitabilities_rel_structure import SuitabilitiesRelStructure
from netex.models.suitability import Suitability
from netex.models.suitable_enumeration import SuitableEnumeration
from netex.models.surface_type_enumeration import SurfaceTypeEnumeration
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.ticket_type_enumeration import TicketTypeEnumeration
from netex.models.ticketing_equipment import TicketingEquipment
from netex.models.ticketing_facility_enumeration import TicketingFacilityEnumeration
from netex.models.ticketing_facility_list import TicketingFacilityList
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.visual_signs_available import VisualSignsAvailable
from netex.models.wheelchair_access import WheelchairAccess


obj = StopPlace(
    id='1',
    name=MultilingualString(
        content=[
            'example',
        ]
    ),
    description=MultilingualString(
        content=[
            'Station example',
        ]
    ),
    centroid=SimplePointVersionStructure(
        location=LocationStructure2(
            longitude=Decimal('-90.131'),
            latitude=Decimal('-87.242'),
            altitude=Decimal('4361.735'),
            pos=Pos(
                value=[
                    1213019939.089,
                    -1811400932.607,
                    1786256506.455,
                    -1948603133.691,
                    1249629996.716,
                    -958099707.906,
                    -2012031523.831,
                    -1087004176.288,
                    48818226.932,
                    1165775037.511,
                    2060289250.744,
                ]
            ),
            precision=Decimal('1106172778.501')
        )
    ),
    accessibility_assessment=AccessibilityAssessment(
        id='1',
        mobility_impaired_access=LimitationStatusEnumeration.FALSE,
        limitations=AccessibilityLimitationsRelStructure(
            accessibility_limitation=AccessibilityLimitation(
                id='1',
                wheelchair_access=WheelchairAccess(

                ),
                step_free_access=StepFreeAccess(

                ),
                escalator_free_access=EscalatorFreeAccess(

                ),
                lift_free_access=LiftFreeAccess(

                ),
                audible_signals_available=AudibleSignalsAvailable(
                    value=LimitationStatusEnumeration.FALSE
                ),
                visual_signs_available=VisualSignsAvailable(

                )
            )
        ),
        suitabilities=SuitabilitiesRelStructure(
            suitability=[
                Suitability(
                    id='1',
                    choice=EncumbranceEnumeration.LUGGAGE_ENCUMBERED,
                    suitable=SuitableEnumeration.SUITABLE
                ),
                Suitability(
                    id='2',
                    choice=MedicalNeedEnumeration.HEART_CONDITION,
                    suitable=SuitableEnumeration.NOT_SUITABLE
                ),
            ]
        ),
        comment=MultilingualString(
            content=[
                'Random text here',
            ]
        )
    ),
    access_modes=[
        AccessModeEnumeration.CAR,
        AccessModeEnumeration.SHUTTLE,
        AccessModeEnumeration.TAXI,
    ],
    cross_road=MultilingualString(
        content=[
            'y',
        ]
    ),
    landmark=MultilingualString(
        content=[
            'a',
        ]
    ),
    choice=OrganisationDerivedViewStructure(
        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
            value='',
            ref='or:nsb'
        ),
        name=MultilingualString(
            content=[
                'Norges Statsbaner',
            ]
        ),
        legal_name=MultilingualString(
            content=[
                'NSB AS',
            ]
        ),
        contact_details=ContactStructure(
            contact_person=MultilingualString(
                content=[
                    'Ola Nordman',
                ]
            ),
            email='ola@nordman.no',
            phone='815 00 888',
            fax='n/a',
            url='http://www.nsb.no',
            further_details=MultilingualString(
                content=[
                    'Hovedkontor / Head office: Schweigaards gate 23',
                ]
            )
        )
    ),
    levels=LevelsRelStructure(
        level_ref_or_level=[
            Level(
                id='1',
                accessibility_assessment=AccessibilityAssessmentVersionedChildStructure(
                    id='1:1',
                    mobility_impaired_access=LimitationStatusEnumeration.FALSE,
                    limitations=AccessibilityLimitationsRelStructure(
                        accessibility_limitation=AccessibilityLimitation(
                            id='1:1',
                            wheelchair_access=WheelchairAccess(

                            ),
                            escalator_free_access=EscalatorFreeAccess(
                                value=LimitationStatusEnumeration.FALSE
                            )
                        )
                    )
                ),
                all_areas_wheelchair_accessible=False
            ),
            Level(
                id='2',
                accessibility_assessment=AccessibilityAssessmentVersionedChildStructure(
                    id='2:1',
                    mobility_impaired_access=LimitationStatusEnumeration.UNKNOWN,
                    limitations=AccessibilityLimitationsRelStructure(
                        accessibility_limitation=AccessibilityLimitation(
                            id='2:1',
                            wheelchair_access=WheelchairAccess(
                                value=LimitationStatusEnumeration.TRUE
                            ),
                            audible_signals_available=AudibleSignalsAvailable(
                                value=LimitationStatusEnumeration.TRUE
                            ),
                            visual_signs_available=VisualSignsAvailable(
                                value=LimitationStatusEnumeration.PARTIAL
                            )
                        )
                    )
                )
            ),
        ]
    ),
    entrances=SiteEntrancesRelStructure(
        parking_entrance_ref_or_entrance_ref_or_entrance=[
            StopPlaceEntrance(
                id='1',
                label=MultilingualString(
                    content=[
                        'HKfVklqhN',
                    ]
                ),
                entrance_type=EntranceEnumeration.AUTOMATIC_DOOR,
                is_external=True,
                is_entry=True,
                is_exit=True,
                width=Decimal('562513008.517'),
                height=Decimal('-381927382.844'),
                dropped_kerb_outside=False,
                drop_off_point_close=True
            ),
        ]
    ),
    transport_mode=AllPublicTransportModesEnumeration.AIR,
    choice_1=AirSubmode(
        value=AirSubmodeEnumeration.DOMESTIC_FLIGHT
    ),
    other_transport_modes=[
        AllPublicTransportModesEnumeration.RAIL,
        AllPublicTransportModesEnumeration.COACH,
        AllPublicTransportModesEnumeration.OTHER,
    ],
    tariff_zones=TariffZoneRefsRelStructure(
        tariff_zone_ref_dummy=[
            TariffZoneRef(
                value='',
                ref='FdtZ'
            ),
        ]
    ),
    stop_place_type=StopTypeEnumeration.AIRPORT,
    border_crossing=False,
    unlocalised_equipments=ExplicitEquipmentsRelStructure(
        choice=[
            PlaceLighting(
                id='1',
                lighting=LightingEnumeration.WELL_LIT,
                always_lit=True
            ),
            RoughSurface(
                id='1',
                surface_type=SurfaceTypeEnumeration.PAVING_STONES,
                suitable_for_cycles=True
            ),
        ]
    ),
    quays=QuaysRelStructure(
        taxi_stand_ref_or_quay_ref_or_quay=[
            QuayRef(
                value='',
                ref='N3'
            ),
            QuayRef(
                value='',
                ref='FUA7zR5XFtz'
            ),
        ]
    ),
    access_spaces=AccessSpacesRelStructure(
        access_space_ref_or_access_space=[
            AccessSpace(
                id='1',
                public_use=PublicUseEnumeration.ALL,
                covered=CoveredEnumeration.INDOORS,
                gated=GatedEnumeration.UNKNOWN,
                lighting=LightingEnumeration.WELL_LIT,
                all_areas_wheelchair_accessible=True,
                level_ref=LevelRef(
                    value='',
                    ref='_4RSP-JIUaPoVU'
                ),
                equipment_places=EquipmentPlacesRelStructure(
                    equipment_place_ref_or_equipment_place=[
                        EquipmentPlace(
                            id='1',
                            centroid=SimplePointVersionStructure(
                                location=LocationStructure2(
                                    longitude=Decimal('-113.148'),
                                    latitude=Decimal('48.875'),
                                    altitude=Decimal('2361.791'),
                                    pos=Pos(
                                        value=[
                                            -447709219.446,
                                            1069447086.17,
                                            1716554799.634,
                                            1601011271.222,
                                            555858469.972,
                                            1516221329.975,
                                            1164762584.304,
                                            1246423152.836,
                                            -462902924.03,
                                            1245379470.608,
                                            -2073897195.559,
                                        ]
                                    ),
                                    precision=Decimal('351685757.438')
                                )
                            ),
                            place_equipments=EquipmentsRelStructure(
                                choice=[
                                    CycleStorageEquipment(
                                        id='1',
                                        number_of_spaces=10,
                                        cycle_storage_type=CycleStorageEnumeration.RAILINGS,
                                        cage=False,
                                        covered=CoveredEnumeration.TRUE
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                place_equipments=PlaceEquipmentsRelStructure(
                    choice=[
                        TicketingEquipment(
                            id='1',
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                                AllPublicTransportModesEnumeration.BUS,
                            ],
                            ticket_machines=True,
                            number_of_machines=4,
                            height_of_machine_interface=Decimal('204835368.789'),
                            ticketing_facility_list=TicketingFacilityList(
                                value=[
                                    TicketingFacilityEnumeration.TICKET_OFFICE,
                                    TicketingFacilityEnumeration.MOBILE_TICKETING,
                                    TicketingFacilityEnumeration.TICKET_MACHINES,
                                ]
                            ),
                            ticketing_service_facility_list=TicketingServiceFacilityList(
                                value=[
                                    TicketingServiceFacilityEnumeration.RESERVATIONS,
                                    TicketingServiceFacilityEnumeration.PURCHASE,
                                ]
                            ),
                            ticket_office=False,
                            ticket_counter=True,
                            number_of_tills=1,
                            queue_management=QueueManagementEnumeration.NONE,
                            payment_methods=[
                                PaymentMethodEnumeration.DEBIT_CARD,
                                PaymentMethodEnumeration.CASH_AND_CARD,
                                PaymentMethodEnumeration.CONTACTLESS_PAYMENT_CARD,
                                PaymentMethodEnumeration.MOBILE_PHONE,
                            ],
                            ticket_types_available=[
                                TicketTypeEnumeration.STANDARD,
                            ],
                            low_counter_access=False
                        ),
                    ]
                ),
                local_services=LocalServicesRelStructure(
                    local_service_ref_or_local_service_or_customer_service=[
                        MeetingPointService(
                            id='1',
                            meeting_point_service_type=MeetingPointEnumeration.MEETING_POINT
                        ),
                    ]
                ),
                entrances=SiteEntrancesRelStructure(
                    parking_entrance_ref_or_entrance_ref_or_entrance=[
                        StopPlaceEntranceRef(
                            value='',
                            ref='fRhCE.'
                        ),
                    ]
                ),
                access_space_type=AccessSpaceTypeEnumeration.BOOKING_HALL
            ),
        ]
    )
)
