from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.border_point import BorderPoint
from netex.models.border_point_ref import BorderPointRef
from netex.models.border_points_in_frame_rel_structure import BorderPointsInFrameRelStructure
from netex.models.branding_ref import BrandingRef
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.check_constraint import CheckConstraint
from netex.models.check_constraints_rel_structure import CheckConstraintsRelStructure
from netex.models.check_process_type_enumeration import CheckProcessTypeEnumeration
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
from netex.models.fare_frame import FareFrame
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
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
                id='SKDUPD_example_7_Tariff_and_Reservation',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of encoding Simple SKDUPD Tariff_and_Reservation example in NeTEx',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op7_cs',
                            xmlns='op7',
                            xmlns_url='http://www.operator.hu/',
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
                        ref='op7_cs'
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
                            id='uic:SKDUPD_example_7_Tariff_and_Reservation',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_7_Tariff_and_Reservation',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2021, 12, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 12, 12, 23, 59, 59),
                                        valid_day_bits='1111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111\n'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='uic:SKDUPD_example_7_Tariff_and_Reservation',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008101003',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'WIEN HBF',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.AT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005501362',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'HEGYESHALOM',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005501347',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'MOSONMAGYAROVAR',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005501289',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'GYOER',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005501131',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'TATABANUA',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005501024',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'BUDAPEST-KELENFOELD',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005510017',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'BUDAPEST-KELETI',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513748',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'SZOLNOK',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513789',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'TOEROEKSZENTMIKLOS',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513821',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'KISIJSALLAS',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513847',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'KARCAG',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513862',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'PUESPOEKLADANY',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513888',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'HAJDUSZOBOSZLO',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005513912',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'DEBRECEN-SZAZABADSAGTELEP',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515123',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'DEBRECEN-SZAZABADSAGTELEP',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515131',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'DEBRECEN-KONDOROS',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515149',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NAGYCSERE',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515156',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'HALAP',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515164',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'VAMOSPERCS',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515172',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'SZENTANNANPUTZU',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005515180',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NYIRABRANY',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005345153',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'VALEA LUI MIHAI',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005345323',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'CAREI',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005345452',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'SATU MARU',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341884',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'ODOREU',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341860',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'MEDIESU AURIT',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341846',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'APA',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341822',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'SEINI',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341779',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'CICARLAU',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:005341638',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'BAIA MARA',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.RO
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='uic:SKDUPD_example_7_Tariff_and_Reservation',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Border points are noted for fares',
                                ]
                            ),
                            border_points=BorderPointsInFrameRelStructure(
                                border_point=[
                                    BorderPoint(
                                        id='uic:008102980_border',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NICKELSDORF GRENZE',
                                            ]
                                        )
                                    ),
                                    BorderPoint(
                                        id='uic:005506015_border',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'HEGYESHALOM GR.',
                                            ]
                                        )
                                    ),
                                    BorderPoint(
                                        id='uic:005509415_border',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NYIRABRANY GR',
                                            ]
                                        )
                                    ),
                                    BorderPoint(
                                        id='uic:005300941_border',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'NYIRABRANY (GR)',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='uic:008102980',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NICKELSDORF GRENZE',
                                            ]
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.AT
                                        ),
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:008102980_border'
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='uic:005506015',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'HEGYESHALOM GR.',
                                            ]
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.HU
                                        ),
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:005506015_border'
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='uic:005509415',
                                        version='any',
                                        name=MultilingualString(
                                            lang='hu',
                                            content=[
                                                'NYIRABRANY GR',
                                            ]
                                        ),
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:005509415_border'
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='uic:005300941',
                                        version='any',
                                        name=MultilingualString(
                                            lang='ro',
                                            content=[
                                                'NYIRABRANY (GR)',
                                            ]
                                        ),
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:005300941_border'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_7_Tariff_and_Reservation',
                            version='any',
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='7',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tariff and Reservation',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.INTERREGIONAL_RAIL
                                            )
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Train',
                                            ref='37',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='Interregional',
                                            ref='122',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(10, 42, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_7_Tariff_and_Reservation'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='CFR Calaton',
                                            ref='uic:1153',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='Train 686',
                                                    version='any',
                                                    ref='686'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='7@008101003+005513862-1',
                                                    version='any',
                                                    branding_ref=BrandingRef(
                                                        value='',
                                                        ref='122',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            '1-14',
                                                        ]
                                                    ),
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='1'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='7@008101003+005513862-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008101003'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:005513862'
                                                    ),
                                                    start_time=XmlTime(10, 46, 0, 0),
                                                    end_time=XmlTime(15, 56, 0, 0)
                                                ),
                                                JourneyPart(
                                                    id='7@005513862+005341638-2',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            '14-34',
                                                        ]
                                                    ),
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='1'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='7@008101003+005513862-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:005513862'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:005341638'
                                                    ),
                                                    start_time=XmlTime(16, 2, 0, 0),
                                                    end_time=XmlTime(22, 8, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='7@005513862+005341638@E122',
                                                                version='any',
                                                                branding_ref=BrandingRef(
                                                                    value='',
                                                                    ref='122',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                service_reservation_facility_list=ServiceReservationFacilityList(
                                                                    value=[
                                                                        ReservationEnumeration.RESERVATIONS_POSSIBLE,
                                                                    ]
                                                                ),
                                                                uic_product_characteristic_list=UicProductCharacteristicList(
                                                                    value=[
                                                                        UicProductCharacteristicEnumeration.TRAIN_WITH_TCV_AND_MARKET_PRICE,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='7@005513862+005341638@F5',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F5',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                fare_classes=FareClasses(
                                                                    value=[
                                                                        FareClassEnumeration.FIRST_CLASS,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='7@005513862+005341638@F72',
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
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='7-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='WIEN HBF',
                                                        version='any',
                                                        ref='uic:008101003'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 42, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='NICKELSDORF GRENZE',
                                                        version='any',
                                                        ref='uic:008102980'
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Border Point',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='7-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='HEGYESHALOM GR.',
                                                        version='any',
                                                        ref='uic:005506015'
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Border Point',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='7-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='HEGYESHALOM',
                                                        version='any',
                                                        ref='uic:005501362'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(11, 28, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='MOSONMAGYAROVAR',
                                                        version='any',
                                                        ref='uic:005501347'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 35, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(11, 36, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='GYOER',
                                                        version='any',
                                                        ref='uic:005501289'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 53, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(11, 56, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='TATABANUA',
                                                        version='any',
                                                        ref='uic:005501131'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(12, 30, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BUDAPEST-KELENFOELD',
                                                        version='any',
                                                        ref='uic:005501024'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(13, 4, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BUDAPEST-KELETI',
                                                        version='any',
                                                        ref='uic:005510017'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 19, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(13, 40, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='SZOLNOK',
                                                        version='any',
                                                        ref='uic:005513748'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 3, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='TOEROEKSZENTMIKLOS',
                                                        version='any',
                                                        ref='uic:005513789'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 16, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 17, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='KISIJSALLAS',
                                                        version='any',
                                                        ref='uic:005513821'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 34, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-13',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='KARCAG',
                                                        version='any',
                                                        ref='uic:005513847'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 44, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 45, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-14',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='POESPOEKLADANY',
                                                        version='any',
                                                        ref='uic:005513862'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(16, 2, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-15',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='HAJDUSZOBOSZLO',
                                                        version='any',
                                                        ref='uic:005513888'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 17, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(16, 18, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-16',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DEBRECEN-SZAZABADSAGTELEP',
                                                        version='any',
                                                        ref='uic:005513912'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 5, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-17',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DEBRECEN-SZAZABADSAGTELEP',
                                                        version='any',
                                                        ref='uic:005515123'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 9, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-18',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='DEBRECEN-KONDOROS',
                                                        version='any',
                                                        ref='uic:005515131'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 13, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 14, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-19',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='NAGYCSERE',
                                                        version='any',
                                                        ref='uic:005515149'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 18, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 19, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-20',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='HALAP',
                                                        version='any',
                                                        ref='uic:005515156'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 23, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 24, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-21',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='VAMOSPERCS',
                                                        version='any',
                                                        ref='uic:005515164'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 37, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-22',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='SZENTANNANPUTZU',
                                                        version='any',
                                                        ref='uic:005515172'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 45, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(17, 45, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-23',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='NYIRABRANY',
                                                        version='any',
                                                        ref='uic:005515180'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(18, 11, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-24',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='NYIRABRANY GR',
                                                        version='any',
                                                        ref='uic:005509415'
                                                    )
                                                ),
                                                Call(
                                                    id='7-25',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='NYIRABRANY (GR)',
                                                        version='any',
                                                        ref='uic:005300941'
                                                    )
                                                ),
                                                Call(
                                                    id='7-26',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='VALEA LUI MIHAI',
                                                        version='any',
                                                        ref='uic:005345153'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 44, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-27',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='CAREI',
                                                        version='any',
                                                        ref='uic:005345323'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 9, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 10, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-28',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='SATU MARU',
                                                        version='any',
                                                        ref='uic:005345452'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 43, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 47, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-29',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='ODOREU',
                                                        version='any',
                                                        ref='uic:005341884'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 57, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 58, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-30',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='MEDIESU AURIT',
                                                        version='any',
                                                        ref='uic:005341860'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 8, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-31',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='APA',
                                                        version='any',
                                                        ref='uic:005341846'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 16, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 17, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-32',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='SEINI',
                                                        version='any',
                                                        ref='uic:005341822'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 30, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-33',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='CICARLAU',
                                                        version='any',
                                                        ref='uic:005341779'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 45, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 46, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='7-34',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='BAIA MARA',
                                                        version='any',
                                                        ref='uic:005341638'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                            ]
                                        ),
                                        check_constraints=CheckConstraintsRelStructure(
                                            check_constraint_ref_or_check_constraint=[
                                                CheckConstraint(
                                                    id='7@0008102980',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='NICKELSDORF GRENZE',
                                                        version='any',
                                                        ref='uic:0008102980'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.OUTGOING_PASSPORT_CONTROL
                                                ),
                                                CheckConstraint(
                                                    id='7@005506015',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='HEGYESHALOM GR.',
                                                        version='any',
                                                        ref='uic:005506015'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.INCOMING_PASSPORT_CONTROL
                                                ),
                                                CheckConstraint(
                                                    id='7@005509415',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='NYIRABRANY GR',
                                                        version='any',
                                                        ref='uic:005509415'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.OUTGOING_PASSPORT_CONTROL
                                                ),
                                                CheckConstraint(
                                                    id='7@005300941r',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='NYIRABRANY (GR)',
                                                        version='any',
                                                        ref='uic:005300941'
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
                                        id='686',
                                        version='any',
                                        for_advertisement='686',
                                        for_production='686'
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
