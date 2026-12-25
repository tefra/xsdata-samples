from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.check_constraint import CheckConstraint
from netex.models.check_constraints_rel_structure import CheckConstraintsRelStructure
from netex.models.check_process_type_enumeration import CheckProcessTypeEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.nuisance_facility_enumeration import NuisanceFacilityEnumeration
from netex.models.nuisance_facility_list import NuisanceFacilityList
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.place_ref import PlaceRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purpose_of_journey_partition_ref import PurposeOfJourneyPartitionRef
from netex.models.rail_submode import RailSubmode
from netex.models.rail_submode_enumeration import RailSubmodeEnumeration
from netex.models.reservation_enumeration import ReservationEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_reservation_facility_list import ServiceReservationFacilityList
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.train_number import TrainNumber
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.train_numbers_in_frame_rel_structure import TrainNumbersInFrameRelStructure
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.type_of_service_ref import TypeOfServiceRef
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.uic_rate_type_enumeration import UicRateTypeEnumeration
from netex.models.uic_train_rate import UicTrainRate
from netex.models.vehicle_journey_ref_structure import VehicleJourneyRefStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 2, 15, 9, 30, 46, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2022, 2, 15, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='SKDUPD_example_4_Load_and_Unload',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of Encoding for Simple SKDUPD Load and Unload example in NeTEx ',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op4_cs',
                            xmlns='op4',
                            xmlns_url='http://www.operator.sl/',
                            description=MultilingualString(
                                content=[
                                    "Operator's data",
                                ]
                            )
                        ),
                        Codespace(
                            id='uic_cs',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='op4_cs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='RF1',
                            version='any',
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='uic:0060',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='uic:SKDUPD_example_2_4_Load_and_unload',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_2_4_Load_and_unload',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2022, 1, 1, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 9, 4, 23, 59, 59),
                                        valid_day_bits='111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111\n'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='SKDUPD_example_4_Load_and_Unload',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:007944700',
                                        version='any',
                                        name=MultilingualString(
                                            lang='si',
                                            content=[
                                                'Nova Gorica',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:007944704',
                                        version='any',
                                        name=MultilingualString(
                                            lang='si',
                                            content=[
                                                'Anhovo',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:007944707',
                                        version='any',
                                        name=MultilingualString(
                                            lang='si',
                                            content=[
                                                'Most Na Soci',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:007944711',
                                        version='any',
                                        name=MultilingualString(
                                            lang='si',
                                            content=[
                                                'Podbrido',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:007944712',
                                        version='any',
                                        name=MultilingualString(
                                            lang='si',
                                            content=[
                                                'Bohinstra Bistrica',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_4_Load_and_Unload',
                            version='any',
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='850',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Classic Train',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.REGIONAL_RAIL
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Regional',
                                            ref='84',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='train',
                                            ref='37',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_2_4_Load_and_unload'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='SZ Pitzniski promet d.o.o',
                                            ref='uic:1170',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='850'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='850@007944700+007944712-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='850'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='850@007944700+007944712-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944700'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944712'
                                                    ),
                                                    start_time=XmlTime(6, 32, 0, 0),
                                                    end_time=XmlTime(8, 27, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='850@F106',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F106',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                luggage_carriage_facility_list=LuggageCarriageFacilityList(
                                                                    value=[
                                                                        LuggageCarriageEnumeration.VEHICLE_TRANSPORT,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='850@F20',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F20',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                nuisance_facility_list=NuisanceFacilityList(
                                                                    value=[
                                                                        NuisanceFacilityEnumeration.NO_SMOKING,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='850@F26',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F26',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                luggage_carriage_facility_list=LuggageCarriageFacilityList(
                                                                    value=[
                                                                        LuggageCarriageEnumeration.CYCLES_ALLOWED,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='850@F5',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F5',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                fare_classes=FareClasses(
                                                                    value=[
                                                                        FareClassEnumeration.SECOND_CLASS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='850@F72',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F72',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                accommodation_facility_list=AccommodationFacilityList(
                                                                    value=[
                                                                        AccommodationFacilityEnumeration.FAMILY_CARRIAGE,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='850@TSF',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='TSF',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                uic_train_rate=UicTrainRate(
                                                                    value=UicRateTypeEnumeration.SPECIAL_FARE
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='850-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Nova Gorica',
                                                        version='any',
                                                        ref='uic:007944700'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 32, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='850-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Anhovoi',
                                                        version='any',
                                                        ref='uic:007944704'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 52, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='850-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Most Na Soci',
                                                        version='any',
                                                        ref='uic:007944707'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 11, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 45, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='850-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Podbrido',
                                                        version='any',
                                                        ref='uic:007944711'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 12, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 17, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='850-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Bohinstra Bistrica',
                                                        version='any',
                                                        ref='uic:007944712'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 27, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='850@reservation',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        ref='R19',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.NO_RESERVATIONS_POSSIBLE,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        check_constraints=CheckConstraintsRelStructure(
                                            check_constraint_ref_or_check_constraint=[
                                                CheckConstraint(
                                                    id='850@007944700@vehicle_loading',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944700'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_LOADING
                                                ),
                                                CheckConstraint(
                                                    id='850@007944707@vehicle_loading',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944707'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_LOADING
                                                ),
                                                CheckConstraint(
                                                    id='850@007944707@vehicle_unloading',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944707'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_UNLOADING
                                                ),
                                                CheckConstraint(
                                                    id='850@007944712@vehicle_unloading',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='uic:007944712'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_UNLOADING
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            train_numbers=TrainNumbersInFrameRelStructure(
                                train_number_or_train_number_ref=[
                                    TrainNumber(
                                        id='850',
                                        version='any',
                                        for_advertisement='850',
                                        for_production='850'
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
