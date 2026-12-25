from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.catering_facility_enumeration import CateringFacilityEnumeration
from netex.models.catering_facility_list import CateringFacilityList
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_view import LineView
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_view import ScheduledStopPointView
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 2, 22, 16, 43, 0),
    participant_ref=ParticipantRef(
        value='TAP'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:Cf_01',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='tap:2010-12-12/2011-12-10_CompositeFrame',
                                version='any',
                                from_date=XmlDateTime(2010, 12, 12, 0, 0, 0),
                                to_date=XmlDateTime(2011, 12, 10, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='tap',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='tap:ServiceCalendarFrame',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='tap:UicOperatingPeriod2011-02-07+2011-08-29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:RessourceFrame:Rf_01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='tap:distributes@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:distributes@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='tap:collects@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:collects@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.COLLECTS,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='tap:operates@0019',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:operates@0019',
                                                    version='any',
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OPERATION,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='Sv01',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2010-12-12/2011-12-10_ServiceFrame',
                                            version='any',
                                            from_date=XmlDateTime(2010, 12, 12, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 12, 10, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='tap:008814002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES MIDI EUROSTAR',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:007015400',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'ST PANCRAS',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:007015440',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EBBSFLEET',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008728107',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'CALAIS FRETHUN',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008722326',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE EUROPE',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='tap:0003',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2010-12-12/2011-12-10_SiteFrame',
                                            version='any',
                                            from_date=XmlDateTime(2010, 12, 12, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 12, 10, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='tap:00199129_2011-02-07/2011-08-29',
                                        version='any',
                                        short_name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='tap:UicOperatingPeriod2011-02-07+2011-08-29'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='9129'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:00199129_2011-02-07/2011-08-29-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008814002'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BRUXELLES MIDI EUROSTAR',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(12, 20, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199129_2011-02-07/2011-08-29-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008722326'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'LILLE EUROPE',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 53, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(12, 56, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199129_2011-02-07/2011-08-29-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008728107'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'CALAIS FRETHUN',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 28, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(13, 32, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199129_2011-02-07/2011-08-29-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:007015440'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'EBBSFLEET',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(13, 18, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199129_2011-02-07/2011-08-29-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:007015400'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'ST PANCRAS',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:00199129_2011-02-07/2011-08-29',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0019'
                                                    ),
                                                    catering_facility_list=CateringFacilityList(
                                                        value=[
                                                            CateringFacilityEnumeration.MEAL_AT_SEAT,
                                                            CateringFacilityEnumeration.BAR,
                                                        ]
                                                    ),
                                                    fare_classes=FareClasses(
                                                        value=[
                                                            FareClassEnumeration.PREMIUM_CLASS,
                                                            FareClassEnumeration.BUSINESS_CLASS,
                                                            FareClassEnumeration.SECOND_CLASS,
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
