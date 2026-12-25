from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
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
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_view import ScheduledStopPointView
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_journey import ServiceJourney
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2009, 2, 24, 16, 32, 0),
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
                                id='tap:2009-02-24T1632_CompositeFrame',
                                version='any',
                                from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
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
                        Codespace(
                            id='uic',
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
                        ref='uic'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='tap:RessourceFrame:Rf_01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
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
                        ServiceCalendarFrame(
                            id='tap:SC_01',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='tap:UicOperatingPeriod:2011-02-07/2011-08-26_111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uic:TIM_001',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='uicvj:393',
                                            version='any',
                                            from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                            to_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                            day_types=DayTypesRelStructure(
                                                day_type_ref_or_day_type_dummy=[
                                                    DayTypeRef(
                                                        value='',
                                                        ref='uic:DT_01'
                                                    ),
                                                ]
                                            )
                                        ),
                                    ]
                                ),
                            ],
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
                                        id='tap:00199121_2011-02-07/2011-08-26',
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
                                                    ref='tap:UicOperatingPeriod:2011-02-07/2011-08-26_111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='9121'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:00199121_2011-02-07/2011-08-26-1',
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
                                                        time=XmlTime(9, 59, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199121_2011-02-07/2011-08-26-2',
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
                                                        time=XmlTime(10, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 35, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:00199121_2011-02-07/2011-08-26-3',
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
                                                        time=XmlTime(10, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:00199121_2011-02-07/2011-08-26',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0019'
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
