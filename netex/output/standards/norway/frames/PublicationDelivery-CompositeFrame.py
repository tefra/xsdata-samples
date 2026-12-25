from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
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
            'PublicationDelivery med CompositeFrame som setter ValidityCondition for -alle- underliggende frames',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='NSR:CompositeFrame:NUMBER',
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
                created=XmlDateTime(2016, 12, 22, 12, 0, 0, 0, 0),
                version='any',
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='NSR:ResourceFrame:NUMBER',
                            version='any'
                        ),
                        SiteFrame(
                            id='NSR:SiteFrame',
                            version='any'
                        ),
                        ServiceFrame(
                            id='NSR:ServiceFrame',
                            version='any'
                        ),
                        ServiceCalendarFrame(
                            id='NRH:ServiceCalendarFrame',
                            version='any'
                        ),
                        TimetableFrame(
                            id='NSR:TimetableFrame:NUMBER',
                            version='any'
                        ),
                    ]
                )
            ),
        ]
    )
)
