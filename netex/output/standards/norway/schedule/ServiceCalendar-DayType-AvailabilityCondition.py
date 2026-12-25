from netex.models.availability_condition_ref import AvailabilityConditionRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.property_of_day_structure import PropertyOfDayStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlPeriod


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 6, 28, 12, 0, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:cf:1',
                version='any',
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='RUT:ServiceCalendarFrame:default',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='RUT:AvailabilityCondition:1',
                                            version='any',
                                            from_date=XmlDateTime(2016, 12, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2016, 12, 23, 24, 0, 0)
                                        ),
                                        AvailabilityCondition(
                                            id='RUT:AvailabilityCondition:2',
                                            version='any',
                                            from_date=XmlDateTime(2016, 12, 24, 0, 0, 0),
                                            to_date=XmlDateTime(2016, 12, 25, 24, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='RUT:DayType:weekdays',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        ref='AvailabilityCondition:1'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Normal ukedag',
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
                                        id='RUT:DayType:weekend',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        ref='AvailabilityCondition:1'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Normal helg',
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
                                        id='RUT:DayType:Christmas',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        ref='AvailabilityCondition:2'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Juledager',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--12-24")
                                                    )
                                                ),
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--12-25")
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='RUT:TimetableFrame:1',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:0700',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:weekdays'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:weekend'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='RUT:TimetableFrame:2',
                            version='any',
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
                                                    ref='RUT:DayType:Christmas'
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
