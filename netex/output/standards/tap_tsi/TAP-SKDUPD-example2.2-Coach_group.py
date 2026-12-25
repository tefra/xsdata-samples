from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.compound_train import CompoundTrain
from netex.models.compound_train_ref import CompoundTrainRef
from netex.models.country_ref import CountryRef
from netex.models.coupled_journey import CoupledJourney
from netex.models.coupled_journeys_in_frame_rel_structure import CoupledJourneysInFrameRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journey_interchanges_in_frame_rel_structure import JourneyInterchangesInFrameRelStructure
from netex.models.journey_meeting import JourneyMeeting
from netex.models.journey_meeting_version_structure import JourneyMeetingVersionStructure
from netex.models.journey_meetings_in_frame_rel_structure import JourneyMeetingsInFrameRelStructure
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_couple import JourneyPartCouple
from netex.models.journey_part_couples_in_frame_rel_structure import JourneyPartCouplesInFrameRelStructure
from netex.models.journey_part_ref import JourneyPartRef
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.powered_train import PoweredTrain
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purpose_of_journey_partition_ref import PurposeOfJourneyPartitionRef
from netex.models.rail_submode import RailSubmode
from netex.models.rail_submode_enumeration import RailSubmodeEnumeration
from netex.models.reason_for_meeting_enumeration import ReasonForMeetingEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_journey_interchange import ServiceJourneyInterchange
from netex.models.service_journey_interchange_version_structure import ServiceJourneyInterchangeVersionStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.tractive_element_type_ref import TractiveElementTypeRef
from netex.models.trailing_element_type_ref import TrailingElementTypeRef
from netex.models.train_block_ref import TrainBlockRef
from netex.models.train_component import TrainComponent
from netex.models.train_components_rel_structure import TrainComponentsRelStructure
from netex.models.train_in_compound_train_versioned_child_structure import TrainInCompoundTrainVersionedChildStructure
from netex.models.train_number import TrainNumber
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.train_numbers_in_frame_rel_structure import TrainNumbersInFrameRelStructure
from netex.models.trains_in_compound_train_rel_structure import TrainsInCompoundTrainRelStructure
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.type_of_service_ref import TypeOfServiceRef
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.unpowered_train import UnpoweredTrain
from netex.models.vehicle_journey_ref import VehicleJourneyRef
from netex.models.vehicle_journey_ref_structure import VehicleJourneyRefStructure
from netex.models.vehicle_journey_refs_rel_structure import VehicleJourneyRefsRelStructure
from netex.models.vehicle_types_in_frame_rel_structure import VehicleTypesInFrameRelStructure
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
                id='SKDUPD_example_2_Coach_Group',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of encoding Simple SKDUPD Coach Group example in NeTEx',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op2_cs',
                            xmlns='op2',
                            xmlns_url='http://www.operator.cz/',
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
                        ref='op2_cs'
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
                            id='uic:SKDUPD_example_2_Coach_group',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='e1:41',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 19, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 1, 25, 0, 0, 0),
                                        valid_day_bits='11100000000000000000000000000000000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='e2:41',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 19, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 1, 25, 23, 59, 59),
                                        valid_day_bits='11100000000000000000000000000000000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='e2:41a',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 19, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 1, 25, 23, 59, 59),
                                        valid_day_bits='11100000000000000000000000000000000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='e2:41b',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 19, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 1, 25, 23, 59, 59),
                                        valid_day_bits='11100000000000000000000000000000000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='e2:41c',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 19, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 1, 25, 23, 59, 59),
                                        valid_day_bits='11100000000000000000000000000000000111'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='SKDUPD_2_example_Coach_Group',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:005103865',
                                        version='any',
                                        name=MultilingualString(
                                            lang='pl',
                                            content=[
                                                'Warszawa Wschodnia',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.PL
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434124',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Bohumin',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005433425',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Breclaw',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005510033',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'Budapest-Nuygati',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='SKDUPD_2_example_Coach_Group',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Physical make up of train',
                                ]
                            ),
                            vehicle_types=VehicleTypesInFrameRelStructure(
                                transport_type_dummy_or_train_dummy=[
                                    CompoundTrain(
                                        id='41',
                                        version='any',
                                        components=TrainsInCompoundTrainRelStructure(
                                            train_in_compound_train=[
                                                TrainInCompoundTrainVersionedChildStructure(
                                                    id='41-1',
                                                    version='any',
                                                    choice=PoweredTrain(
                                                        id='41',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Engine',
                                                            ]
                                                        ),
                                                        self_propelled=True,
                                                        transport_mode=AllPublicTransportModesEnumeration.INTERCITY_RAIL,
                                                        components=TrainComponentsRelStructure(
                                                            train_component_ref_or_train_component=[
                                                                TrainComponent(
                                                                    id='41-1',
                                                                    version='any',
                                                                    choice=TractiveElementTypeRef(
                                                                        value='',
                                                                        ref='engine26',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                TrainInCompoundTrainVersionedChildStructure(
                                                    id='41@C-407-1',
                                                    version='any',
                                                    choice=UnpoweredTrain(
                                                        id='C-407',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Coach Group C-407',
                                                            ]
                                                        ),
                                                        self_propelled=False,
                                                        components=TrainComponentsRelStructure(
                                                            train_component_ref_or_train_component=[
                                                                TrainComponent(
                                                                    id='C-407-1',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-407 Coach 1',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon756',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                                TrainComponent(
                                                                    id='C-407-2',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-407 Coach 2',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon1234',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                                TrainComponent(
                                                                    id='C-407-3',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-407 Coach 3',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon12564',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                TrainInCompoundTrainVersionedChildStructure(
                                                    id='41@C-457-2',
                                                    version='any',
                                                    choice=UnpoweredTrain(
                                                        id='C-457',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Coach Group C-407',
                                                            ]
                                                        ),
                                                        self_propelled=False,
                                                        components=TrainComponentsRelStructure(
                                                            train_component_ref_or_train_component=[
                                                                TrainComponent(
                                                                    id='C-457-1',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-457 Coach 1',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon2245',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                                TrainComponent(
                                                                    id='C-457-2',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-457 Coach 2',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon888',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                TrainInCompoundTrainVersionedChildStructure(
                                                    id='41@C-477-3',
                                                    version='any',
                                                    choice=UnpoweredTrain(
                                                        id='C-477',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Coach Group C-407',
                                                            ]
                                                        ),
                                                        self_propelled=False,
                                                        components=TrainComponentsRelStructure(
                                                            train_component_ref_or_train_component=[
                                                                TrainComponent(
                                                                    id='C-477-1',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-477 Coach 1',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon233',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                                TrainComponent(
                                                                    id='C-477-2',
                                                                    version='any',
                                                                    label=MultilingualString(
                                                                        content=[
                                                                            'C-477 Coach 2',
                                                                        ]
                                                                    ),
                                                                    choice=TrailingElementTypeRef(
                                                                        value='',
                                                                        ref='waggon817',
                                                                        version_ref='EXTERNAL'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_2a_Coach_Group_(AsJourneyParts)',
                            version='any',
                            description=MultilingualString(
                                content=[
                                    'This representation represents the journey as seen by the passenger \n\t\t\t               A single journey with three parts, each with a different Coach train number to  ',
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='e1:41',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connecting to',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Coach Group',
                                            ref='31',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='e1:41'
                                                ),
                                            ]
                                        ),
                                        vehicle_type_ref_or_train_ref=CompoundTrainRef(
                                            value='',
                                            version='any',
                                            ref='41'
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CD',
                                            ref='uic:1154',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='e1:41'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='e1:41@005103865+005433124-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41@005103865+005433124-1'
                                                    ),
                                                    train_number_ref=TrainNumberRef(
                                                        value='',
                                                        version='any',
                                                        ref='e1:C-407'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Warsaw',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(11, 41, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='coach_group',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='e1:41@005433124+005433425-2',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41@005103865+005433124-1'
                                                    ),
                                                    train_number_ref=TrainNumberRef(
                                                        value='',
                                                        version='any',
                                                        ref='e1:C-457'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    ),
                                                    start_time=XmlTime(11, 41, 0, 0),
                                                    end_time=XmlTime(15, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='coach_group',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='e1:41@005433425+005510033-3',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e1:41@005103865+005433124-1'
                                                    ),
                                                    train_number_ref=TrainNumberRef(
                                                        value='',
                                                        version='any',
                                                        ref='e1:C-477'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Budapest-Nuygati',
                                                        version='any',
                                                        ref='uic:005510033'
                                                    ),
                                                    start_time=XmlTime(15, 0, 0, 0),
                                                    end_time=XmlTime(17, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='coach_group',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='e1:41-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Warszawa Wschodnia',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    )
                                                ),
                                                Call(
                                                    id='e1:41-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    )
                                                ),
                                                Call(
                                                    id='e1:41-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    )
                                                ),
                                                Call(
                                                    id='e1:41-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Budapest-Nuygati',
                                                        version='any',
                                                        ref='uic:005510033'
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            train_numbers=TrainNumbersInFrameRelStructure(
                                train_number_or_train_number_ref=[
                                    TrainNumber(
                                        id='e1:41',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Train 41  / Reservations 31',
                                            ]
                                        ),
                                        for_advertisement='31',
                                        for_production='41'
                                    ),
                                    TrainNumber(
                                        id='e1:C-407',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 407',
                                            ]
                                        ),
                                        for_advertisement='C-407'
                                    ),
                                    TrainNumber(
                                        id='e1:C-457',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 457',
                                            ]
                                        ),
                                        for_advertisement='C-457'
                                    ),
                                    TrainNumber(
                                        id='e1:C-477',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 477',
                                            ]
                                        ),
                                        for_advertisement='C-477'
                                    ),
                                ]
                            ),
                            journey_interchanges=JourneyInterchangesInFrameRelStructure(
                                service_journey_pattern_interchange_or_service_journey_interchange=[
                                    ServiceJourneyInterchange(
                                        id='2+407',
                                        version='any',
                                        stay_seated=True,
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
                                                ref='e1:41'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='407',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='2+457',
                                        version='any',
                                        stay_seated=False,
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
                                                ref='e1:41'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='457',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='2+477',
                                        version='any',
                                        stay_seated=False,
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
                                                ref='e1:41'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='477',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_2b_Coach_Group_(AsSeparateJourneys)',
                            version='any',
                            description=MultilingualString(
                                content=[
                                    'This representation represents the journey as seen by the operational system  \n\t\t\t               There are three different trains that are coupled together  as a single train, \n\t\t\t                representing the  splitting at off coaches at each stage',
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='e2:41',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connecting to',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Coach Group',
                                            ref='31',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='e2:41'
                                                ),
                                            ]
                                        ),
                                        vehicle_type_ref_or_train_ref=CompoundTrainRef(
                                            value='',
                                            version='any',
                                            ref='41'
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CD',
                                            ref='uic:1154',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='Train 41',
                                                    version='any',
                                                    ref='e2:41'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='e2:41-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Warszawa Wschodnia',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    )
                                                ),
                                                Call(
                                                    id='e2:41-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    )
                                                ),
                                                Call(
                                                    id='e2:41-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    )
                                                ),
                                                Call(
                                                    id='e2:41-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Budapest-Nuygati',
                                                        version='any',
                                                        ref='uic:005510033'
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='e2:41a',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connecting to: Coaches C407  Warsaw  Bohumin ',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Coach Group',
                                            ref='31',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='e2:41a'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CD',
                                            ref='uic:1154',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:C-407'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='e2:41a@005103865+005433124-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41a'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41a@005103865+005433124-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Warsaw',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(11, 41, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='e2:41b',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connecting to  Warsaw  Breclaw',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Coach Group',
                                            ref='31',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='e2:41b'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CD',
                                            ref='uic:1154',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:C-457'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='e2:41b@005103865+005433124-2',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41b'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41b@005103865+005433124-2'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Warsaw',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(11, 41, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='e2:41b@005433124+005433425-2',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41b'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41b@005103865+005433124-2'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    ),
                                                    start_time=XmlTime(11, 41, 0, 0),
                                                    end_time=XmlTime(15, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='e2:41c',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connecting to: Warsaw   Budapest-Nuygati',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Coach Group',
                                            ref='31',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='e2:41c'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CD',
                                            ref='uic:1154',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:C-477'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='e2:41c@005103865+005433124-3',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c@005103865+005433124-3'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Warsaw',
                                                        version='any',
                                                        ref='uic:005103865'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(11, 41, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='e2:41c@005433124+005433425-3',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c@005103865+005433124-3'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    ),
                                                    start_time=XmlTime(11, 41, 0, 0),
                                                    end_time=XmlTime(15, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='e2:41c@005433425+005510033-3',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='e2:41c@005103865+005433124-3'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Breclaw',
                                                        version='any',
                                                        ref='uic:005433425'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='Budapest-Nuygati',
                                                        version='any',
                                                        ref='uic:005510033'
                                                    ),
                                                    start_time=XmlTime(15, 0, 0, 0),
                                                    end_time=XmlTime(17, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='join Split',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            train_numbers=TrainNumbersInFrameRelStructure(
                                train_number_or_train_number_ref=[
                                    TrainNumber(
                                        id='e2:41',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Train 41',
                                            ]
                                        ),
                                        for_advertisement='31',
                                        for_production='41'
                                    ),
                                    TrainNumber(
                                        id='e2:C-407',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 407',
                                            ]
                                        ),
                                        for_advertisement='C-407'
                                    ),
                                    TrainNumber(
                                        id='e2:C-457',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 457',
                                            ]
                                        ),
                                        for_advertisement='C-457'
                                    ),
                                    TrainNumber(
                                        id='e2:C-477',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Coach group 477',
                                            ]
                                        ),
                                        for_advertisement='C-477'
                                    ),
                                ]
                            ),
                            journey_part_couples=JourneyPartCouplesInFrameRelStructure(
                                journey_part_couple=[
                                    JourneyPartCouple(
                                        id='e2:005103865+005434124-1',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Warsaw -Bohumin',
                                            ]
                                        ),
                                        start_time=XmlTime(6, 57, 0, 0),
                                        end_time=XmlTime(11, 41, 0, 0),
                                        from_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Warsaw',
                                            version='any',
                                            ref='uic:005103865'
                                        ),
                                        to_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Bohumin',
                                            version='any',
                                            ref='uic:005434124'
                                        ),
                                        main_part_ref=JourneyPartRefStructure(
                                            value='',
                                            version='any',
                                            ref='e2:41b@005103865+005433124-2'
                                        ),
                                        journey_parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41a@005103865+005433124-1'
                                                ),
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41b@005103865+005433124-2'
                                                ),
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41c@005103865+005433124-3'
                                                ),
                                            ]
                                        ),
                                        train_number_ref=TrainNumberRef(
                                            value='Train 41, Reservation 31',
                                            version='any',
                                            ref='e2:41'
                                        )
                                    ),
                                    JourneyPartCouple(
                                        id='e2:005434124+005433425-2',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Bohumin Breclaw',
                                            ]
                                        ),
                                        start_time=XmlTime(11, 41, 0, 0),
                                        end_time=XmlTime(15, 0, 0, 0),
                                        from_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Bohumin',
                                            version='any',
                                            ref='uic:005434124'
                                        ),
                                        to_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Breclaw',
                                            version='any',
                                            ref='uic:005433425'
                                        ),
                                        main_part_ref=JourneyPartRefStructure(
                                            value='',
                                            version='any',
                                            ref='e2:41b@005103865+005433124-2'
                                        ),
                                        journey_parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41b@005433124+005433425-2'
                                                ),
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41c@005433124+005433425-3'
                                                ),
                                            ]
                                        ),
                                        train_number_ref=TrainNumberRef(
                                            value='Train 41, Reservation 31',
                                            version='any',
                                            ref='e2:41'
                                        )
                                    ),
                                    JourneyPartCouple(
                                        id='e2:005433425+005510033-3',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Breclaw to Budapest-Nuygati',
                                            ]
                                        ),
                                        start_time=XmlTime(11, 41, 0, 0),
                                        end_time=XmlTime(15, 0, 0, 0),
                                        from_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Breclaw',
                                            version='any',
                                            ref='uic:005433425'
                                        ),
                                        to_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='Budapest-Nuygati',
                                            version='any',
                                            ref='uic:005510033'
                                        ),
                                        main_part_ref=JourneyPartRefStructure(
                                            value='',
                                            version='any',
                                            ref='e2:41b@005433425+005510033'
                                        ),
                                        journey_parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPartRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41c@005433425+005510033-3'
                                                ),
                                            ]
                                        ),
                                        train_number_ref=TrainNumberRef(
                                            value='Train 41, Reservation 31',
                                            version='any',
                                            ref='e2:41'
                                        )
                                    ),
                                ]
                            ),
                            coupled_journeys=CoupledJourneysInFrameRelStructure(
                                coupled_journey=[
                                    CoupledJourney(
                                        id='e2:41',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Warsaw to Budapest',
                                            ]
                                        ),
                                        train_block_ref=TrainBlockRef(
                                            value='',
                                            ref='e2:005433425+005510033',
                                            version_ref='EXTERNAL'
                                        ),
                                        journeys=VehicleJourneyRefsRelStructure(
                                            vehicle_journey_ref=[
                                                VehicleJourneyRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41'
                                                ),
                                                VehicleJourneyRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41a'
                                                ),
                                                VehicleJourneyRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41b'
                                                ),
                                                VehicleJourneyRef(
                                                    value='',
                                                    version='any',
                                                    ref='e2:41c'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            journey_meetings=JourneyMeetingsInFrameRelStructure(
                                journey_meeting=[
                                    JourneyMeeting(
                                        id='2@005433124',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Drop off Coaches that stop at Bohumin c 407',
                                            ]
                                        ),
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='e2:41'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='e2:41a',
                                                version_ref='EXTERNAL'
                                            ),
                                        ],
                                        reason=ReasonForMeetingEnumeration.SPLITTING
                                    ),
                                    JourneyMeeting(
                                        id='2@005433425',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Drop off Coaches that stop at Breclaw  c457 ',
                                            ]
                                        ),
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='e2:41'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='e2:41b',
                                                version_ref='EXTERNAL'
                                            ),
                                        ],
                                        reason=ReasonForMeetingEnumeration.SPLITTING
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
