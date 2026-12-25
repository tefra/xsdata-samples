from netex.models.accommodation import Accommodation
from netex.models.accommodation_facility import AccommodationFacility
from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.accommodations_rel_structure import AccommodationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.assistance_facility_enumeration import AssistanceFacilityEnumeration
from netex.models.assistance_facility_list import AssistanceFacilityList
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.catering_facility_enumeration import CateringFacilityEnumeration
from netex.models.catering_facility_list import CateringFacilityList
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.couchette_facility import CouchetteFacility
from netex.models.couchette_facility_enumeration import CouchetteFacilityEnumeration
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.fare_class import FareClass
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
                id='SKDUPD_example_1_Classic_train',
                version='any',
                responsibility_set_ref_attribute='0010',
                name=MultilingualString(
                    content=[
                        'Example of encoding Simple SKDUPD Classic Train example in NeTEx',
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
                            id='uic:SKDUPD_example_1_Classic_train',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_1_Classic_train',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2022, 3, 28, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 6, 18, 23, 59, 59),
                                        valid_day_bits='11111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='uic:SKDUPD_example_1_Classic_train',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Location / Station SKDUPD_Classic Train example in NeTex. Declaration of stops ',
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:001002326',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Helsinki',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000010',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Pasil',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000018',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Tikkurila',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000100',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Lahti',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000480',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Kouvola',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000495',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Lapeenranta',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000499',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Joutseno',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000603',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Station Imatra',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000507',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Simpele',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000510',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Parikkala',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000966',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Kehsalahti',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000453',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Kitee',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:001000460',
                                        version='any',
                                        name=MultilingualString(
                                            lang='fi',
                                            content=[
                                                'Joensu',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FI
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_1_Classic_train',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Uic Example of a very simple train timetable',
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='1',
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
                                        departure_time=XmlTime(6, 57, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_1_Classic_train'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='VR',
                                            ref='uic:0010',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='1'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='1@001002326+001000460-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='1'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='1@001002326+001000460-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:001002326'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='uic:001000460'
                                                    ),
                                                    start_time=XmlTime(6, 57, 0, 0),
                                                    end_time=XmlTime(11, 41, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='1@63',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='63',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                accommodations=AccommodationsRelStructure(
                                                                    accommodation_ref_or_accommodation=[
                                                                        Accommodation(
                                                                            id='1@63',
                                                                            version='any',
                                                                            fare_class=FareClass(
                                                                                value=FareClassEnumeration.SECOND_CLASS
                                                                            ),
                                                                            accommodation_facility=AccommodationFacility(
                                                                                value=AccommodationFacilityEnumeration.COUCHETTE
                                                                            ),
                                                                            couchette_facility=CouchetteFacility(
                                                                                value=CouchetteFacilityEnumeration.C4
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='1@S11',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='S11',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                accommodations=AccommodationsRelStructure(
                                                                    accommodation_ref_or_accommodation=[
                                                                        Accommodation(
                                                                            id='1@S11',
                                                                            version='any',
                                                                            fare_class=FareClass(
                                                                                value=FareClassEnumeration.FIRST_CLASS
                                                                            ),
                                                                            accommodation_facility=AccommodationFacility(
                                                                                value=AccommodationFacilityEnumeration.SINGLE_SLEEPER
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='1@S27',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='S27',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                assistance_facility_list=AssistanceFacilityList(
                                                                    value=[
                                                                        AssistanceFacilityEnumeration.WHEELCHAIR_ASSISTANCE,
                                                                    ]
                                                                ),
                                                                mobility_facility_list=MobilityFacilityList(
                                                                    value=[
                                                                        MobilityFacilityEnumeration.ONBOARD_ASSISTANCE,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='1@F4',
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
                                                                id='1@F48',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='F48',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                accommodation_facility_list=AccommodationFacilityList(
                                                                    value=[
                                                                        AccommodationFacilityEnumeration.FAMILY_CARRIAGE,
                                                                    ]
                                                                )
                                                            ),
                                                            ServiceFacilitySet(
                                                                id='1@F5',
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
                                                                id='1@F9',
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
                                                            ServiceFacilitySet(
                                                                id='1@R13',
                                                                version='any',
                                                                type_of_facility_ref=TypeOfFacilityRef(
                                                                    value='',
                                                                    ref='R13',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                                service_reservation_facility_list=ServiceReservationFacilityList(
                                                                    value=[
                                                                        ReservationEnumeration.RESERVATIONS_COMPULSORY,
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
                                                    id='1-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Helsinki',
                                                        version='any',
                                                        ref='uic:001002326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 57, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Pasil',
                                                        version='any',
                                                        ref='uic:001000010'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 3, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Tikkurila',
                                                        version='any',
                                                        ref='uic:001000018'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 12, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 14, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Lahti',
                                                        version='any',
                                                        ref='uic:001000100'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 49, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 51, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Kouvola',
                                                        version='any',
                                                        ref='uic:001000480'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 19, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 23, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Lapeenranta',
                                                        version='any',
                                                        ref='uic:001000495'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 9, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Joutseno',
                                                        version='any',
                                                        ref='uic:001000499'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 25, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Imatra',
                                                        version='any',
                                                        ref='uic:001000603'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 37, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 40, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Simpele',
                                                        version='any',
                                                        ref='uic:001000507'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 6, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 7, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Parikkala',
                                                        version='any',
                                                        ref='uic:001000510'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 20, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 22, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Kehsalahti',
                                                        version='any',
                                                        ref='uic:001000966'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 44, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 45, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Kitee',
                                                        version='any',
                                                        ref='uic:001000453'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(11, 4, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='1-13',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Joensu',
                                                        version='any',
                                                        ref='uic:001000460'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 41, 0, 0)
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
                                                    id='1@reservation',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        ref='R13',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.NO_RESERVATIONS_POSSIBLE,
                                                        ]
                                                    ),
                                                    uic_product_characteristic_list=UicProductCharacteristicList(
                                                        value=[
                                                            UicProductCharacteristicEnumeration.ALL_INCLUSIVE_PRICE,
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
                                        id='1',
                                        version='any',
                                        for_advertisement='13',
                                        for_production='1'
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
