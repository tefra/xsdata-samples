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
from netex.models.service_calendar_frame_ref import ServiceCalendarFrameRef
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2017, 1, 2, 12, 0, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:CompositeFrame:1',
                version='any',
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='RUT:ServiceCalendarFrame:1',
                            version='any',
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='RUT:DayType:ukedag-normaldrift',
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
                                                        DayOfWeekEnumeration.WEEKDAYS,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:helg-normaldrift',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Helg',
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
                                        id='RUT:DayType:ukedag-romjul',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Julen',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='RUT:DayType:helg-nyttar',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Julen',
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
                                ]
                            ),
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    OperatingPeriod(
                                        id='RUT:OperatingPeriod:desember-for-jul',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 12, 1, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 12, 23, 24, 0, 0)
                                    ),
                                    OperatingPeriod(
                                        id='RUT:OperatingPeriod:romjul-helligdager',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 12, 24, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 12, 26, 24, 0, 0)
                                    ),
                                    OperatingPeriod(
                                        id='RUT:OperatingPeriod:romjul',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 12, 27, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 12, 29, 24, 0, 0)
                                    ),
                                    OperatingPeriod(
                                        id='RUT:OperatingPeriod:nyttar-helg',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2017, 12, 30, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2017, 1, 31, 24, 0, 0)
                                    ),
                                ]
                            ),
                            day_type_assignments=DayTypeAssignmentsInFrameRelStructure(
                                day_type_assignment=[
                                    DayTypeAssignment(
                                        id='RUT:DayTypeAssignment:desember-for-jul-uke',
                                        version='any',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='any',
                                            ref='RUT:OperatingPeriod:desember-for-jul'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='RUT:DayType:ukedag-normaldrift'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='RUT:DayTypeAssignment:desember-for-jul-helg',
                                        version='any',
                                        order=1,
                                        choice=OperatingPeriodRef(
                                            value='',
                                            version='any',
                                            ref='RUT:OperatingPeriod:desember-for-jul'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='RUT:DayType:helg-normaldrift'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='RUT:TimetableFrame:desember-for-jul',
                            version='any',
                            service_calendar_frame_ref=ServiceCalendarFrameRef(
                                value='',
                                version='any',
                                ref='RUT:ServiceCalendarFrame:1'
                            ),
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:0800',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-normaldrift'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-romjul'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:1000',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-normaldrift'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:helg-normaldrift'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:1200',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-normaldrift'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-romjul'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:1800',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-normaldrift'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:ukedag-romjul'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:helg-normaldrift'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:helg-nyttar'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:2200',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:helg-nyttar'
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
