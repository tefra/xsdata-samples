from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_assignment import DayTypeAssignment
from netex.models.day_type_assignments_in_frame_rel_structure import DayTypeAssignmentsInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.entity_in_version_structure import DayType
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_period import OperatingPeriod
from netex.models.operating_period_ref import OperatingPeriodRef
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.publication_delivery import PublicationDelivery
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2017, 3, 14, 13, 37, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='NSR:CompositeFrame:1',
                version='1',
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='NSR:ServiceCalendarFrame:1',
                            version='1',
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='NSR:DayType:Weekdays',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'Departure every day of week',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.WEEKDAYS,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='NSR:DayType:Weekend',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'Departure in the weekend',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.WEEKEND,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='NSR:DayType:Tuesday-and-Thursday',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'Tuesday and Thursday departures',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.TUESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='NSR:DayType:Wednesday',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'Wednesday departure',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='NSR:DayType:April-6',
                                        version='1'
                                    ),
                                ]
                            ),
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    OperatingPeriod(
                                        id='NSR:OperatingPeriod:1',
                                        version='1',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 3, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 4, 6, 0, 0, 0)
                                    ),
                                    OperatingPeriod(
                                        id='NSR:OperatingPeriod:2',
                                        version='1',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 4, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 5, 6, 0, 0, 0)
                                    ),
                                ]
                            ),
                            day_type_assignments=DayTypeAssignmentsInFrameRelStructure(
                                day_type_assignment=[
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:1',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:1'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Weekdays'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:11',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:2'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Weekdays'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:2',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:1'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Weekend'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:22',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:2'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Weekend'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:222',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:2'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Weekend'
                                        ),
                                        is_available=False
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:3',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:2'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Tuesday-and-Thursday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:33',
                                        version='1',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='1',
                                            ref='NSR:OperatingPeriod:2'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Wednesday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='NSR:DayTypeAssignment:99',
                                        version='1',
                                        order=1,
                                        choice=XmlDate(2017, 4, 6),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='1',
                                            ref='NSR:DayType:Tuesday-and-Thursday'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='NSR:TimetableFrame:1',
                            version='1',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='NSR:ServiceJourney:1',
                                        version='1',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='1',
                                                    ref='NSR:DayType:Weekdays'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='NSR:ServiceJourney:2',
                                        version='1',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='1',
                                                    ref='NSR:DayType:Weekend'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='NSR:ServiceJourney:3',
                                        version='1',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='1',
                                                    ref='NSR:DayType:Tuesday-and-Thursday'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='1',
                                                    ref='NSR:DayType:Wednesday'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='NSR:ServiceJourney:99',
                                        version='1',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='1',
                                                    ref='NSR:DayType:April-6'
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
