from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.country_ref import CountryRef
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
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.mobility_facility_enumeration import MobilityFacilityEnumeration
from netex.models.mobility_facility_list import MobilityFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_comms_facility_enumeration import PassengerCommsFacilityEnumeration
from netex.models.passenger_comms_facility_list import PassengerCommsFacilityList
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
from netex.models.service_link import ServiceLink
from netex.models.service_link_ref_structure import ServiceLinkRefStructure
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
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
from netex.models.uic_product_characteristic_enumeration import UicProductCharacteristicEnumeration
from netex.models.uic_product_characteristic_list import UicProductCharacteristicList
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
                id='SKDUPD_example_3_Leo_Express',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of Encoding for   SKDUPD example Leo_Express in NeTEx',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op_cs',
                            xmlns='op',
                            xmlns_url='http://www.operator.fi/',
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
                        ref='op_cs'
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
                            id='uic:SKDUPD_example_2_3_Leo_Express',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_2_3_Leo_Express',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2022, 4, 1, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 12, 10, 23, 59, 59),
                                        valid_day_bits='11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='SKDUPD_example_3_Leo_Express',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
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
                                        id='uic:005434364',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Ostrava Hlavni Nadrazi',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434434',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Ostrava Svinov',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434694',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Studenka',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434804',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Suchdol Nad Ordrou',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005433722',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Hranice Na Morave',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434662',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Prerov',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434362',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Olomouc Hlavni Nadrazi',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005433312',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Cervenka',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005434282',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Mohelnice',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005435502',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Zabreh Na Morave',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005453613',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Pardubice Hlavni Nadrazi',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005453414',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Kolin',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005457176',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Praha-Libin',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005457076',
                                        version='any',
                                        name=MultilingualString(
                                            lang='cz',
                                            content=[
                                                'Praha Hlavni Nadrazin',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.CZ
                                        )
                                    ),
                                ]
                            ),
                            service_links=ServiceLinksInFrameRelStructure(
                                service_link=[
                                    ServiceLink(
                                        id='005434124+005434364',
                                        version='any',
                                        distance=Decimal(8700),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Bohumin',
                                            version='any',
                                            ref='uic:005434124'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Ostrava Hlavni Nadrazi',
                                            version='any',
                                            ref='uic:005434364'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434364+005434434',
                                        version='any',
                                        distance=Decimal(5300),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Ostrava Hlavni Nadrazi',
                                            version='any',
                                            ref='uic:005434364'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Ostrava Svinov',
                                            version='any',
                                            ref='uic:005434434'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434434+005434694',
                                        version='any',
                                        distance=Decimal(17200),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Ostrava Svinov',
                                            version='any',
                                            ref='uic:005434434'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Studenka',
                                            version='any',
                                            ref='uic:005434694'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434694+005434804',
                                        version='any',
                                        distance=Decimal(12000),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Studenka',
                                            version='any',
                                            ref='uic:005434694'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Suchdol Nad Ordrou',
                                            version='any',
                                            ref='uic:005434804'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434804+005433722',
                                        version='any',
                                        distance=Decimal(20900),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Suchdol Nad Ordrou',
                                            version='any',
                                            ref='uic:005434804'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Hranice Na Morave',
                                            version='any',
                                            ref='uic:005433722'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005433722+005434662',
                                        version='any',
                                        distance=Decimal(28300),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Hranice Na Morave',
                                            version='any',
                                            ref='uic:005433722'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Prerov',
                                            version='any',
                                            ref='uic:005434662'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434662+005434362',
                                        version='any',
                                        distance=Decimal(22300),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Prerov',
                                            version='any',
                                            ref='uic:005434662'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Olomouc Hlavni Nadrazi',
                                            version='any',
                                            ref='uic:005434362'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434362+005433312',
                                        version='any',
                                        distance=Decimal(21000),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Olomouc Hlavni Nadrazi',
                                            version='any',
                                            ref='uic:005434362'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Cervenka',
                                            version='any',
                                            ref='uic:005433312'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005433312+005434282',
                                        version='any',
                                        distance=Decimal(12700),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Cervenka',
                                            version='any',
                                            ref='uic:005433312'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Mohelnice',
                                            version='any',
                                            ref='uic:005434282'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005434282+005435502',
                                        version='any',
                                        distance=Decimal(11800),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Mohelnice',
                                            version='any',
                                            ref='uic:005434282'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Zabreh Na Morave',
                                            version='any',
                                            ref='uic:005435502'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005435502+005453613',
                                        version='any',
                                        distance=Decimal(99100),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Zabreh Na Morave',
                                            version='any',
                                            ref='uic:005435502'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Pardubice Hlavni Nadrazi',
                                            ref='uic:005453613'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005453613+005453414',
                                        version='any',
                                        distance=Decimal(42000),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Pardubice Hlavni Nadrazi',
                                            version='any',
                                            ref='uic:005453613'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Kolin',
                                            ref='uic:005453414'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005453414+005457176',
                                        version='any',
                                        distance=Decimal(56700),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Kolin',
                                            version='any',
                                            ref='uic:005453414'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Praha-Libin',
                                            version='any',
                                            ref='uic:005457176'
                                        )
                                    ),
                                    ServiceLink(
                                        id='005457176+005457076',
                                        version='any',
                                        distance=Decimal(5700),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='Praha-Libin',
                                            version='any',
                                            ref='uic:005457176'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='Praha Hlavni Nadrazin',
                                            version='any',
                                            ref='uic:005457076'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_3_Leo_Express',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='41',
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
                                                value=RailSubmodeEnumeration.LONG_DISTANCE
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Intercity',
                                            ref='63',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Intercity',
                                            ref='9',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(6, 36, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_2_3_Leo_Express'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='LE',
                                            ref='uic:3244',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='410'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='41@005434124+005434124-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='41'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='41@005434124+005434124-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(9, 55, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='41@005434124+005434124@F47',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F47',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                passenger_comms_facility_list=PassengerCommsFacilityList(
                                                                    value=[
                                                                        PassengerCommsFacilityEnumeration.POWER_SUPPLY_SOCKETS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='41@005434124+005434124@F21',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F21',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                mobility_facility_list=MobilityFacilityList(
                                                                    value=[
                                                                        MobilityFacilityEnumeration.SUITABLE_FOR_HEAVILIY_DISABLED,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='41@005434124+005434124@28',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F28',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                mobility_facility_list=MobilityFacilityList(
                                                                    value=[
                                                                        MobilityFacilityEnumeration.SUITABLE_FOR_WHEELCHAIRS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='41@005434124+005434124@F4',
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
                                                                id='41@005434124+005434124@F45',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F45',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                passenger_comms_facility_list=PassengerCommsFacilityList(
                                                                    value=[
                                                                        PassengerCommsFacilityEnumeration.POWER_SUPPLY_SOCKETS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='41@005434124+005434124@F5',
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='41-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Bohumin',
                                                        version='any',
                                                        ref='uic:005434124'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434124+005434364'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 36, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Ostrava Hlavni Nadrazi',
                                                        version='any',
                                                        ref='uic:005434364'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434364+005434434'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 42, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 44, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-41',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Ostrava Svinov',
                                                        version='any',
                                                        ref='uic:005434434'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434434+005434694'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 50, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 52, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Studenka',
                                                        version='any',
                                                        ref='uic:005434694'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434694+005434804'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 1, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 2, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Suchdol Nad Ordrou',
                                                        version='any',
                                                        ref='uic:005434804'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434804+005433722'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 9, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Hranice Na Morave',
                                                        version='any',
                                                        ref='uic:005433722'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005433722+005434662'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 22, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 23, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Prerov',
                                                        version='any',
                                                        ref='uic:005434662'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434662+005434362'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 39, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 44, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Olomouc Hlavni Nadrazi',
                                                        version='any',
                                                        ref='uic:005434362'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434362+005433312'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 0, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Cervenka',
                                                        version='any',
                                                        ref='uic:005433312'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005433312+005434282'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='41-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Mohelnice',
                                                        version='any',
                                                        ref='uic:005434282'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005434282+005435502'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='41-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Zabreh Na Morave',
                                                        version='any',
                                                        ref='uic:005435502'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005435502+005453613'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 21, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 22, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Pardubice Hlavni Nadrazi',
                                                        version='any',
                                                        ref='uic:005453613'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005453613+005453414'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 34, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 35, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-14',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Kolin',
                                                        version='any',
                                                        ref='uic:005453414'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005453414+005457176'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 55, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='41-15',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Praha-Libin',
                                                        version='any',
                                                        ref='uic:005457176'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='005457176+005457076'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 32, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='41-16',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Praha Hlavni Nadrazin',
                                                        version='any',
                                                        ref='uic:005457076'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 39, 0, 0)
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
                                                    id='41@reservation',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        ref='R11',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.RESERVATIONS_POSSIBLE,
                                                        ]
                                                    ),
                                                    uic_product_characteristic_list=UicProductCharacteristicList(
                                                        value=[
                                                            UicProductCharacteristicEnumeration.TARIFF_COMMUN_VOYAGEURS,
                                                        ]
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
                                        id='410',
                                        version='any',
                                        for_advertisement='410',
                                        for_production='410'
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
