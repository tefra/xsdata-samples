from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.bus_submode import BusSubmode
from netex.models.bus_submode_enumeration import BusSubmodeEnumeration
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.check_constraint import CheckConstraint
from netex.models.check_constraint_delay import CheckConstraintDelay
from netex.models.check_constraint_delays_rel_structure import CheckConstraintDelaysRelStructure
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
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.place_ref import PlaceRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.reservation_enumeration import ReservationEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_reservation_facility_list import ServiceReservationFacilityList
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_service_ref import TypeOfServiceRef
from netex.models.uic_operating_period import UicOperatingPeriod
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
                id='SKDUPD_example_6_CheckIn',
                version='any',
                name=MultilingualString(
                    content=[
                        'Example of Encoding for Simple SKDUPD CheckIn example in NeTEx ',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op6_cs',
                            xmlns='op6',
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
                        ref='op6_cs'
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
                            id='uic:SKDUPD_example_6_CheckIn',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_example_6_CheckIn',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2022, 1, 29, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2022, 4, 16, 23, 59, 59),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='SKDUPD_example_6_CheckIn',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008600824',
                                        version='any',
                                        name=MultilingualString(
                                            lang='dk',
                                            content=[
                                                'Nyekoebing G',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DK
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008600830',
                                        version='any',
                                        name=MultilingualString(
                                            lang='dk',
                                            content=[
                                                'Gedser Faerge',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.DK
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_example_6CheckIn',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='6',
                                        data_source_ref_attribute='uic:0060',
                                        changed=XmlDateTime(2022, 1, 26, 9, 51, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Check In',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        transport_submode=TransportSubmode(
                                            choice=BusSubmode(
                                                value=BusSubmodeEnumeration.EXPRESS_BUS
                                            )
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='bus',
                                            ref='32',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(8, 6, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_example_6_CheckIn'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='Movia',
                                            ref='uic:X284',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    ref='74000015'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='6-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Nyekoebing G',
                                                        version='any',
                                                        ref='uic:008600824'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 6, 0, 0)
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Check in time 0803',
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='6-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='Gedser Faerge',
                                                        version='any',
                                                        ref='uic:008600830'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 46, 0, 0)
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
                                                    id='6@F26',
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
                                                    id='6@F5',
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
                                                    id='6@F72',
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
                                                    id='6@reservation',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        ref='19',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.RESERVATIONS_COMPULSORY,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        check_constraints=CheckConstraintsRelStructure(
                                            check_constraint_ref_or_check_constraint=[
                                                CheckConstraint(
                                                    id='6@008600824@checkin',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='uic:008600824'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.BOARDING,
                                                    delays=CheckConstraintDelaysRelStructure(
                                                        check_constraint_delay_ref_or_check_constraint_delay=[
                                                            CheckConstraintDelay(
                                                                id='6@008600824@checkin',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Checking minimum duration',
                                                                    ]
                                                                ),
                                                                minimum_likely_delay=XmlDuration("PT3M")
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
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
