from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.border_point import BorderPoint
from netex.models.border_point_ref import BorderPointRef
from netex.models.border_points_in_frame_rel_structure import BorderPointsInFrameRelStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.catering_facility_enumeration import CateringFacilityEnumeration
from netex.models.catering_facility_list import CateringFacilityList
from netex.models.check_constraint import CheckConstraint
from netex.models.check_constraints_rel_structure import CheckConstraintsRelStructure
from netex.models.check_process_type_enumeration import CheckProcessTypeEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection_certainty_enumeration import ConnectionCertaintyEnumeration
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.fare_frame import FareFrame
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journey_interchanges_in_frame_rel_structure import JourneyInterchangesInFrameRelStructure
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.place_ref import PlaceRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purpose_of_journey_partition_ref import PurposeOfJourneyPartitionRef
from netex.models.quay import Quay
from netex.models.quay_assignment_view import QuayAssignmentView
from netex.models.quay_ref_structure import QuayRefStructure
from netex.models.quay_type_enumeration import QuayTypeEnumeration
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
from netex.models.service_journey_interchange import ServiceJourneyInterchange
from netex.models.service_journey_interchange_version_structure import ServiceJourneyInterchangeVersionStructure
from netex.models.service_reservation_facility_list import ServiceReservationFacilityList
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.train_number import TrainNumber
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.train_numbers_in_frame_rel_structure import TrainNumbersInFrameRelStructure
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_equipment_ref import TypeOfEquipmentRef
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_service_ref import TypeOfServiceRef
from netex.models.types_of_equipment_rel_structure import TypesOfEquipmentRelStructure
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.vehicle_journey_ref import VehicleJourneyRef
from netex.models.vehicle_journey_ref_structure import VehicleJourneyRefStructure
from netex.models.vehicle_journey_stop_assignment import VehicleJourneyStopAssignment
from netex.models.vehicle_journey_stop_assignments_in_frame_rel_structure import VehicleJourneyStopAssignmentsInFrameRelStructure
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
                id='SKDUPD_example_5_Interchange',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of encoding Simple SKDUPD Interchange example in NeTEx',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op5_cs',
                            xmlns='op5',
                            xmlns_url='http://www.sbb.ch/',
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
                        ref='op5_cs'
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
                            id='uic:SKDUPD_example_5_Interchange',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_5_Interchange',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2022, 3, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 3, 18, 23, 59, 59),
                                        valid_day_bits='10000001'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='uic:SKDUPD_example_5_Interchange',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008500010',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BASEL SBB',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CH
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008500090',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BASEL BAD',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CH
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008014350',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'FREIBURG/BREISGAU HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CH
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008014309',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'OFFENBURG',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008014277',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BADEN BADEN',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008014228',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'KARLSRUHE HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008014008',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'MANNHEIM HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008061676',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'FRANKFURT (M) FLUGHAFEN FERNBF HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008015588',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'SIEGBURG-BONNF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008015458',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'KOELN HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008008094',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'DUSSELDORF HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008010316',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'DUISBURG HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008010184',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'ESSEN HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008010179',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BOCHUM HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008010053',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'DORTMUND HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DE
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='uic:SKDUPD_example_5_Interchange',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Border points are noted for fares',
                                ]
                            ),
                            border_points=BorderPointsInFrameRelStructure(
                                border_point=[
                                    BorderPoint(
                                        id='uic:008014431_border',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BASEL BAD BF',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='uic:008014431',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BASEL BAD BF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CH
                                        ),
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:008014431_border'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_5_Interchange',
                            version='any',
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='100',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Interchange',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.HIGH_SPEED_RAIL
                                            )
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='high-speed train',
                                            ref='8',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_5_Interchange'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='DB Vertrieb GBH',
                                            ref='uic:1180',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='100'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='100@008500010+008010053-1',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stops 1 -16',
                                                        ]
                                                    ),
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='5'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='100@008500010+008010053-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008500010'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008010053'
                                                    ),
                                                    start_time=XmlTime(19, 13, 0, 0),
                                                    end_time=XmlTime(23, 11, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='100@E51',
                                                                version='any',
                                                                other_facilities=TypesOfEquipmentRelStructure(
                                                                    type_of_equipment_ref_or_type_of_equipment=[
                                                                        TypeOfEquipmentRef(
                                                                            value='',
                                                                            ref='51',
                                                                            version_ref='EXTERNAL'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='100@F106',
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
                                                                id='100@F4',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F4',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                fare_classes=FareClasses(
                                                                    value=[
                                                                        FareClassEnumeration.FIRST_CLASS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='100@F5',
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
                                                                id='100@F72',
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
                                                        ]
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='100@008500010+008015458-1',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stops 1-11',
                                                        ]
                                                    ),
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='5'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='100@008500010+008010053-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008500010'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008010053'
                                                    ),
                                                    start_time=XmlTime(19, 13, 0, 0),
                                                    end_time=XmlTime(23, 4, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='100@F9',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F9',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                catering_facility_list=CateringFacilityList(
                                                                    value=[
                                                                        CateringFacilityEnumeration.RESTAURANT,
                                                                    ]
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
                                                    id='100-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BASEL SBB',
                                                        version='any',
                                                        ref='uic:008500010'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 13, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            label='11'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BASEL BAD',
                                                        version='any',
                                                        ref='uic:008500090'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Border Point',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='100-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BASEL BAD BF',
                                                        version='any',
                                                        ref='uic:008014431'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 19, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014431@4',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='4'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 22, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014431@4',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='4'
                                                        )
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Border Point',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='100-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='FREIBURG/BREISGAU HBF',
                                                        version='any',
                                                        ref='uic:008014350'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 54, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014350@1',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='1'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 55, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014350@1',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='1'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='OFFENBURG',
                                                        version='any',
                                                        ref='uic:008014309'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 24, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014309@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 26, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014309@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BADEN_BADEN',
                                                        version='any',
                                                        ref='uic:008014277'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 40, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014277@4',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='4'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 41, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014277@4',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='4'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='KARLSRUHE HBF',
                                                        version='any',
                                                        ref='uic:008014228'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 1, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='100-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='MANNHEIM HBF',
                                                        version='any',
                                                        ref='uic:008014008'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 35, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014008@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 37, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008014008@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='FRANKFURT(M) FLUGHAFEN FERNBF HBF',
                                                        version='any',
                                                        ref='uic:008061676'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 10, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008061676@6',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='Fern 6'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(22, 12, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008061676@6',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='Fern 6'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='SIEGBURG-BONNF',
                                                        version='any',
                                                        ref='uic:008015588'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 47, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008015588@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(22, 48, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008015588@3',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='3'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='KOELN HBF ',
                                                        version='any',
                                                        ref='uic:008015458'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 4, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008015458@5',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='5'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 11, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008015458@5',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='5'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DUSSELDORF HBF',
                                                        version='any',
                                                        ref='uic:008008094'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 32, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008008094@17',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='17'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 34, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008008094@17',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='17'
                                                        )
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Border Point',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='100-13',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DUISBURG HBF',
                                                        version='any',
                                                        ref='uic:008010316'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 46, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010316@13',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='13'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 48, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010316@13',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='13'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-14',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='ESSEN HBF',
                                                        version='any',
                                                        ref='uic:008010184'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 58, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010184@6',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='6'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(1, 0, 0, 0),
                                                        day_offset=1,
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010184@6',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='6'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-15',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BOCHUM HBF',
                                                        version='any',
                                                        ref='uic:008010179'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 8, 0, 0),
                                                        day_offset=1,
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010179@5',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='5'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 9, 0, 0),
                                                        day_offset=1,
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010179@5',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='5'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='100-16',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DORTMUND HBF',
                                                        version='any',
                                                        ref='uic:008010053'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 21, 0, 0),
                                                        day_offset=1,
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='008010053@8',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='8'
                                                        )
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
                                                    id='100@reservation',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        ref='11',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.RESERVATIONS_POSSIBLE,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        check_constraints=CheckConstraintsRelStructure(
                                            check_constraint_ref_or_check_constraint=[
                                                CheckConstraint(
                                                    id='7@008500090@ch',
                                                    version='any',
                                                    name=MultilingualString(
                                                        lang='hu',
                                                        content=[
                                                            'NICKELSDORF GRENZE',
                                                        ]
                                                    ),
                                                    place_ref=PlaceRef(
                                                        value='NICKELSDORF GRENZE',
                                                        version='any',
                                                        ref='uic:008500090'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.OUTGOING_PASSPORT_CONTROL
                                                ),
                                                CheckConstraint(
                                                    id='7@008014431@db',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='BASEL BAD BF',
                                                        version='any',
                                                        ref='uic:008014431'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.INCOMING_PASSPORT_CONTROL
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            train_numbers=TrainNumbersInFrameRelStructure(
                                train_number_or_train_number_ref=[
                                    TrainNumber(
                                        id='100',
                                        version='any',
                                        for_advertisement='100',
                                        for_production='100'
                                    ),
                                ]
                            ),
                            vehicle_journey_stop_assignments=VehicleJourneyStopAssignmentsInFrameRelStructure(
                                vehicle_journey_stop_assignment=[
                                    VehicleJourneyStopAssignment(
                                        id='100@008014008',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Indicates platform to go to for   train',
                                            ]
                                        ),
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:008014008'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=Quay(
                                            id='008014008@3',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Platform 3',
                                                ]
                                            ),
                                            public_code=PublicCodeStructure(
                                                value='3'
                                            ),
                                            quay_type=QuayTypeEnumeration.RAIL_PLATFORM
                                        ),
                                        vehicle_journey_ref=[
                                            VehicleJourneyRef(
                                                value='',
                                                ref='2135',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    VehicleJourneyStopAssignment(
                                        id='100@11008015458',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Indicates platform to go to for   train',
                                            ]
                                        ),
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:008015458'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=Quay(
                                            id='008015458@5',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Platform 5',
                                                ]
                                            ),
                                            public_code=PublicCodeStructure(
                                                value='5'
                                            ),
                                            quay_type=QuayTypeEnumeration.RAIL_PLATFORM
                                        ),
                                        vehicle_journey_ref=[
                                            VehicleJourneyRef(
                                                value='',
                                                ref='2304',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                ]
                            ),
                            journey_interchanges=JourneyInterchangesInFrameRelStructure(
                                service_journey_pattern_interchange_or_service_journey_interchange=[
                                    ServiceJourneyInterchange(
                                        id='5+008014008+590',
                                        version='any',
                                        stay_seated=False,
                                        connection_certainty=ConnectionCertaintyEnumeration.NORMALLY_GUARANTEED,
                                        minimum_transfer_time=XmlDuration("PT4M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='uic:008014008'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='uic:008014008'
                                        ),
                                        to_visit_number=1,
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='100'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='590',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='5+008015458+2210',
                                        version='any',
                                        stay_seated=False,
                                        connection_certainty=ConnectionCertaintyEnumeration.GUARANTEED,
                                        minimum_transfer_time=XmlDuration("PT4M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='uic:008015458'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='uic:008015458'
                                        ),
                                        to_visit_number=1,
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='100'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='2210',
                                                version_ref='EXTERNAL'
                                            ),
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
