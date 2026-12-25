from decimal import Decimal
from netex.models.accommodation import Accommodation
from netex.models.accommodation_facility import AccommodationFacility
from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodations_rel_structure import AccommodationsRelStructure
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
from netex.models.check_constraint_delay import CheckConstraintDelay
from netex.models.check_constraint_delays_rel_structure import CheckConstraintDelaysRelStructure
from netex.models.check_constraints_rel_structure import CheckConstraintsRelStructure
from netex.models.check_process_type_enumeration import CheckProcessTypeEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection_certainty_enumeration import ConnectionCertaintyEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.family_facility_enumeration import FamilyFacilityEnumeration
from netex.models.family_facility_list import FamilyFacilityList
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.fare_frame import FareFrame
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_interchanges_in_frame_rel_structure import JourneyInterchangesInFrameRelStructure
from netex.models.journey_meeting import JourneyMeeting
from netex.models.journey_meeting_version_structure import JourneyMeetingVersionStructure
from netex.models.journey_meetings_in_frame_rel_structure import JourneyMeetingsInFrameRelStructure
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.machine_readable_enumeration import MachineReadableEnumeration
from netex.models.meal_facility_enumeration import MealFacilityEnumeration
from netex.models.meal_facility_list import MealFacilityList
from netex.models.media_type_enumeration import MediaTypeEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.onward_service_link_view import OnwardServiceLinkView
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_comms_facility_enumeration import PassengerCommsFacilityEnumeration
from netex.models.passenger_comms_facility_list import PassengerCommsFacilityList
from netex.models.place_ref import PlaceRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purpose_of_journey_partition_ref import PurposeOfJourneyPartitionRef
from netex.models.quay_assignment_view import QuayAssignmentView
from netex.models.quay_ref_structure import QuayRefStructure
from netex.models.reason_for_meeting_enumeration import ReasonForMeetingEnumeration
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
from netex.models.service_link import ServiceLink
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
from netex.models.service_reservation_facility_list import ServiceReservationFacilityList
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.train_number import TrainNumber
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.train_numbers_in_frame_rel_structure import TrainNumbersInFrameRelStructure
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.type_of_service_ref import TypeOfServiceRef
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.uic_product_characteristic_enumeration import UicProductCharacteristicEnumeration
from netex.models.uic_product_characteristic_list import UicProductCharacteristicList
from netex.models.value_set import ValueSet
from netex.models.vehicle_journey_ref_structure import VehicleJourneyRefStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 12, 17, 9, 30, 46, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2022, 12, 17, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='SKDUPD_basic_example',
                version='any',
                name=MultilingualString(
                    content=[
                        'Data for Simple SKDUPD example',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op_cs',
                            xmlns='op',
                            xmlns_url='http://www.operator.gr/',
                            description=MultilingualString(
                                content=[
                                    "Operator's data - specific to operator",
                                ]
                            )
                        ),
                        Codespace(
                            id='uic_cs',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC stop  and RU/operator data - standardised across companies within UIC scope',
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
                        ServiceCalendarFrame(
                            id='uic:SKDUPD_basic_example',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='uic:SKDUPD_basic_example_operatingperiod',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='uic:SKDUPD_basic_example',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Location / STation SKDUPD_example example ',
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='006070001',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Station 1',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='006070013',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Station 2',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    ScheduledStopPoint(
                                        id='006070016',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Station 3',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            ),
                            service_links=ServiceLinksInFrameRelStructure(
                                service_link=[
                                    ServiceLink(
                                        id='006070001+006070013',
                                        version='any',
                                        distance=Decimal(190),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070001'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        )
                                    ),
                                    ServiceLink(
                                        id='u006070013+006070016',
                                        version='any',
                                        distance=Decimal(200),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070016'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='SKDUPD_basic_example',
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
                                        id='3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'ALPHA TANGO',
                                            ]
                                        ),
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='',
                                            ref='84',
                                            version_ref='EXTERNAL'
                                        ),
                                        type_of_service_ref=TypeOfServiceRef(
                                            value='',
                                            ref='3',
                                            version_ref='EXTERNAL'
                                        ),
                                        departure_time=XmlTime(5, 3, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='uic:SKDUPD_basic_example_operatingperiod'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='',
                                            ref='uic:0060',
                                            version_ref='EXTERNAL'
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='Advertised as 33',
                                                    version='any',
                                                    ref='3'
                                                ),
                                            ]
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='3@006070001+006070016-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='Alpha Tango',
                                                        version='any',
                                                        ref='3'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='3@006070001+006070016-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070001'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070016'
                                                    ),
                                                    start_time=XmlTime(5, 3, 0, 0),
                                                    end_time=XmlTime(5, 0, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='Facilities-006070001+00607001-1*3',
                                                                version='any',
                                                                family_facility_list=FamilyFacilityList(
                                                                    value=[
                                                                        FamilyFacilityEnumeration.NURSERY_SERVICE,
                                                                    ]
                                                                ),
                                                                fare_classes=FareClasses(
                                                                    value=[
                                                                        FareClassEnumeration.FIRST_CLASS,
                                                                        FareClassEnumeration.SECOND_CLASS,
                                                                    ]
                                                                ),
                                                                meal_facility_list=MealFacilityList(
                                                                    value=[
                                                                        MealFacilityEnumeration.BREAKFAST,
                                                                    ]
                                                                ),
                                                                luggage_carriage_facility_list=LuggageCarriageFacilityList(
                                                                    value=[
                                                                        LuggageCarriageEnumeration.CYCLES_ALLOWED,
                                                                    ]
                                                                ),
                                                                accommodations=AccommodationsRelStructure(
                                                                    accommodation_ref_or_accommodation=[
                                                                        Accommodation(
                                                                            id='Facilities-006070001+00607001-1*3',
                                                                            version='any',
                                                                            accommodation_facility=AccommodationFacility(
                                                                                value=AccommodationFacilityEnumeration.PULLMAN_COACH
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='3@006070001+006070013-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='Alpha Tango',
                                                        version='any',
                                                        ref='3'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='3@006070001+006070013-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070001'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070013'
                                                    ),
                                                    start_time=XmlTime(5, 3, 0, 0),
                                                    end_time=XmlTime(4, 45, 0, 0),
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                                JourneyPart(
                                                    id='3@006070013+006070016-1',
                                                    version='any',
                                                    parent_journey_ref=VehicleJourneyRefStructure(
                                                        value='Alpha Tango',
                                                        version='any',
                                                        ref='3'
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='3@006070001+006070016-1'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070013'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='006070016'
                                                    ),
                                                    start_time=XmlTime(4, 45, 0, 0),
                                                    end_time=XmlTime(4, 0, 0, 0),
                                                    end_time_day_offset=1,
                                                    purpose_of_journey_partition_ref=PurposeOfJourneyPartitionRef(
                                                        value='',
                                                        ref='facilities',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    facilities=ServiceFacilitySetsRelStructure(
                                                        restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                            ServiceFacilitySet(
                                                                id='Facilities',
                                                                version='any',
                                                                catering_facility_list=CateringFacilityList(
                                                                    value=[
                                                                        CateringFacilityEnumeration.RESTAURANT,
                                                                    ]
                                                                ),
                                                                passenger_comms_facility_list=PassengerCommsFacilityList(
                                                                    value=[
                                                                        PassengerCommsFacilityEnumeration.POWER_SUPPLY_SOCKETS,
                                                                        PassengerCommsFacilityEnumeration.TELEPHONE,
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
                                                    id='3-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070001'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=OnwardServiceLinkView(
                                                        to_point_ref=ScheduledStopPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='006070013'
                                                        ),
                                                        distance=Decimal(190)
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(5, 3, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                ref='006070001@1',
                                                                version_ref='EXTERNAL'
                                                            ),
                                                            label='1'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='3-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070013'
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=OnwardServiceLinkView(
                                                        to_point_ref=ScheduledStopPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='006070016'
                                                        ),
                                                        distance=Decimal(200)
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(4, 45, 0, 0),
                                                        day_offset=1,
                                                        for_alighting=False,
                                                        choice=QuayAssignmentView(
                                                            label='3'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(4, 0, 0, 0),
                                                        day_offset=1,
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(
                                                            label='3'
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='3-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070016'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(5, 0, 0, 0),
                                                        day_offset=1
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
                                                        ref='R11',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    service_reservation_facility_list=ServiceReservationFacilityList(
                                                        value=[
                                                            ReservationEnumeration.NO_RESERVATIONS_POSSIBLE,
                                                        ]
                                                    ),
                                                    uic_product_characteristic_list=UicProductCharacteristicList(
                                                        value=[
                                                            UicProductCharacteristicEnumeration.TARIFF_COMMUN_VOYAGEURS,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        check_constraints=CheckConstraintsRelStructure(
                                            check_constraint_ref_or_check_constraint=[
                                                CheckConstraint(
                                                    id='3@006070001@vehicle_loading',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Vehicle Loading',
                                                        ]
                                                    ),
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070001'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_LOADING,
                                                    delays=CheckConstraintDelaysRelStructure(
                                                        check_constraint_delay_ref_or_check_constraint_delay=[
                                                            CheckConstraintDelay(
                                                                id='3@006070001',
                                                                version='any',
                                                                minimum_likely_delay=XmlDuration("PT40M")
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                CheckConstraint(
                                                    id='3@006070001@checkin',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Check in',
                                                        ]
                                                    ),
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070001'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.BOARDING,
                                                    delays=CheckConstraintDelaysRelStructure(
                                                        check_constraint_delay_ref_or_check_constraint_delay=[
                                                            CheckConstraintDelay(
                                                                id='3@006070001@checkin',
                                                                version='any',
                                                                minimum_likely_delay=XmlDuration("PT10M")
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                CheckConstraint(
                                                    id='3@006070013@border',
                                                    version='any',
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070013'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.INCOMING_PASSPORT_CONTROL
                                                ),
                                                CheckConstraint(
                                                    id='3@006070016@vehicle_unloading',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Vehicle Unloading',
                                                        ]
                                                    ),
                                                    place_ref=PlaceRef(
                                                        value='',
                                                        version='any',
                                                        ref='006070016'
                                                    ),
                                                    check_process=CheckProcessTypeEnumeration.VEHICLE_UNLOADING,
                                                    delays=CheckConstraintDelaysRelStructure(
                                                        check_constraint_delay_ref_or_check_constraint_delay=[
                                                            CheckConstraintDelay(
                                                                id='3@006070016',
                                                                version='any',
                                                                minimum_likely_delay=XmlDuration("PT40M")
                                                            ),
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
                                        id='3',
                                        version='any',
                                        for_advertisement='33',
                                        for_production='3'
                                    ),
                                ]
                            ),
                            journey_meetings=JourneyMeetingsInFrameRelStructure(
                                journey_meeting=[
                                    JourneyMeeting(
                                        id='3@02',
                                        version='any',
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='ALPHA TANGO',
                                                version='any',
                                                ref='3'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='02',
                                                version_ref='EXTERNAL'
                                            ),
                                        ],
                                        reason=ReasonForMeetingEnumeration.JOINING
                                    ),
                                    JourneyMeeting(
                                        id='3@03',
                                        version='any',
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='ALPHA TANGO',
                                                version='any',
                                                ref='3'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='03',
                                                version_ref='EXTERNAL'
                                            ),
                                        ],
                                        reason=ReasonForMeetingEnumeration.SPLITTING
                                    ),
                                ]
                            ),
                            journey_interchanges=JourneyInterchangesInFrameRelStructure(
                                service_journey_pattern_interchange_or_service_journey_interchange=[
                                    ServiceJourneyInterchange(
                                        id='3@45',
                                        version='any',
                                        stay_seated=False,
                                        connection_certainty=ConnectionCertaintyEnumeration.NOT_GUARANTEED,
                                        minimum_transfer_time=XmlDuration("PT10M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='ALPHA TANGO',
                                                version='any',
                                                ref='3'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='45',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='3@60',
                                        version='any',
                                        stay_seated=False,
                                        connection_certainty=ConnectionCertaintyEnumeration.NORMALLY_GUARANTEED,
                                        minimum_transfer_time=XmlDuration("PT30M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='ALPHA TANGO',
                                                version='any',
                                                ref='3'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='60',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='3@75',
                                        version='any',
                                        stay_seated=False,
                                        connection_certainty=ConnectionCertaintyEnumeration.GUARANTEED,
                                        minimum_transfer_time=XmlDuration("PT10M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='006070013'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='ALPHA TANGO',
                                                version='any',
                                                ref='3'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='75',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='uic:SKDUPD_basic_example',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Border points are noted for fares',
                                ]
                            ),
                            border_points=BorderPointsInFrameRelStructure(
                                border_point=[
                                    BorderPoint(
                                        id='uic:006070013_border',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Station 2 Border point',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='uic:006070013',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Station 2',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        border_point_ref=BorderPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:006070013_border'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='uic:SKDUPD_basic_example',
                            version='any',
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='uic:SKDUPD_basic_example',
                                        version='any',
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='test_example',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Car boarding pass',
                                                        ]
                                                    ),
                                                    media_type=MediaTypeEnumeration.PAPER_TICKET,
                                                    machine_readable=[
                                                        MachineReadableEnumeration.ANPR,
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
            ),
        ]
    )
)
