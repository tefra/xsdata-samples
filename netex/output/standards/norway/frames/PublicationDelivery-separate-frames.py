from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.timetable_frame import TimetableFrame
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 12, 22, 12, 0, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='NSR'
    ),
    description=MultilingualString(
        content=[
            'PublicationDelivery med separate frames og ValidityCondition per frame',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ResourceFrame(
                id='NSR:ResourceFrame:NUMBER',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:ResourceFrame',
                                version='any'
                            ),
                        ]
                    ),
                ],
                version='any'
            ),
            SiteFrame(
                id='NSR:SiteFrame',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:SiteFrame',
                                version='any'
                            ),
                        ]
                    ),
                ],
                version='any'
            ),
            ServiceFrame(
                id='NSR:ServiceFrame',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:ServiceFrame',
                                version='any'
                            ),
                        ]
                    ),
                ],
                version='any'
            ),
            ServiceCalendarFrame(
                id='NRH:ServiceCalendarFrame',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:CalendarFrame',
                                version='any'
                            ),
                        ]
                    ),
                ],
                version='any'
            ),
            TimetableFrame(
                id='NSR:TimetableFrame:NUMBER',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:NUMBER',
                                version='any'
                            ),
                        ]
                    ),
                ],
                version='any'
            ),
        ]
    )
)
