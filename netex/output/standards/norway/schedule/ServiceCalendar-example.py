from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_assignment import DayTypeAssignment
from netex.models.day_type_assignments_in_frame_rel_structure import DayTypeAssignmentsInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import OperatingDay
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_pattern_ref import JourneyPatternRef
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_day_ref import OperatingDayRef
from netex.models.operating_day_ref_structure import OperatingDayRefStructure
from netex.models.operating_days_in_frame_rel_structure import OperatingDaysInFrameRelStructure
from netex.models.operating_period import OperatingPeriod
from netex.models.operating_period_ref import OperatingPeriodRef
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.property_of_day_structure import PropertyOfDayStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.route import Route
from netex.models.route_ref import RouteRef
from netex.models.route_refs_rel_structure import RouteRefsRelStructure
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.sections_in_sequence_rel_structure import JourneyPattern
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timeband import Timeband
from netex.models.timebands_in_frame_rel_structure import TimebandsInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.week_of_month_enumeration import WeekOfMonthEnumeration
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlPeriod
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 6, 28, 12, 0, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NHR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:cf:1',
                version='any',
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='RUT:ServiceCalendarFrame:1',
                            version='any',
                            service_calendar=ServiceCalendar(
                                id='RUT:ServiceCalendar',
                                version='any',
                                name=MultilingualString(
                                    content=[
                                        'Ukedager',
                                    ]
                                ),
                                from_date=XmlDate(2016, 4, 1),
                                to_date=XmlDate(2016, 8, 31)
                            ),
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='RUT:DayType:weekdays',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Ukedager',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.MONDAY,
                                                        DayOfWeekEnumeration.TUESDAY,
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:Saturday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Lordag',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.SATURDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:Sunday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Sondag',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.SUNDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:SpringMarketDay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Market day',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.SUNDAY,
                                                    ],
                                                    weeks_of_month=[
                                                        WeekOfMonthEnumeration.VALUE_3,
                                                        WeekOfMonthEnumeration.VALUE_4,
                                                    ],
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.MonthOfYear(
                                                        value=XmlPeriod("--04")
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:ConstitutionDay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'National constitution day 17. may',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--05-17")
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            timebands=TimebandsInFrameRelStructure(
                                timeband=[
                                    Timeband(
                                        id='RUT:Timeband:TM15',
                                        version='any',
                                        start_time_or_start_event=XmlTime(0, 15, 0, 0),
                                        choice=[
                                            XmlTime(0, 15, 0, 0),
                                        ]
                                    ),
                                ]
                            ),
                            operating_days=OperatingDaysInFrameRelStructure(
                                operating_day=[
                                    OperatingDay(
                                        id='RUT:OperatingDay:default:1',
                                        version='any',
                                        calendar_date=XmlDate(2016, 5, 1),
                                        earliest_time=XmlTime(10, 10, 0, 0)
                                    ),
                                    OperatingDay(
                                        id='RUT:od:default:2',
                                        version='any',
                                        calendar_date=XmlDate(2016, 7, 7),
                                        earliest_time=XmlTime(11, 11, 0, 0),
                                        day_length=XmlDuration("PT5H10M")
                                    ),
                                ]
                            ),
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    OperatingPeriod(
                                        id='RUT:op:default',
                                        version='any',
                                        from_operating_day_ref_or_from_date=OperatingDayRefStructure(
                                            value='',
                                            ref='RUT:OperatingDay:default:1'
                                        ),
                                        to_operating_day_ref_or_to_date=OperatingDayRefStructure(
                                            value='',
                                            ref='RUT:od:default:2'
                                        )
                                    ),
                                ]
                            ),
                            day_type_assignments=DayTypeAssignmentsInFrameRelStructure(
                                day_type_assignment=[
                                    DayTypeAssignment(
                                        id='RUT:DayTypeAssignment:date',
                                        version='any',
                                        order=1,
                                        choice=XmlDate(2016, 5, 17),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='RUT:DayType:Sunday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='RUT:DayTypeAssignment:day',
                                        version='any',
                                        order=1,
                                        choice=OperatingDayRef(
                                            value='',
                                            ref='RUT:OperatingDay:default:1'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='RUT:DayType:Sunday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='RUT:DayTypeAssignment:period',
                                        version='any',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            ref='RUT:OperatingPeriod:default'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='RUT:DayType:weekdays'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='RUT:sf:1',
                            version='any',
                            routes=RoutesInFrameRelStructure(
                                route_dummy=[
                                    Route(
                                        id='RUT:rt:default',
                                        version='any'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='RUT:line:default',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'default',
                                            ]
                                        ),
                                        routes=RouteRefsRelStructure(
                                            route_ref=[
                                                RouteRef(
                                                    value='',
                                                    ref='RUT:rt:default'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    JourneyPattern(
                                        id='RUT:JourneyPattern:default',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='RUT:tf:1',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:default',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='RUT:DayType:weekdays'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    ref='RUT:DayType:Saturday'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    ref='RUT:DayType:Sunday'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=JourneyPatternRef(
                                            value='',
                                            ref='RUT:JourneyPattern:default'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='RUT:line:default'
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
