from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GTFS Trip data  (CalendarDates.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ServiceCalendarFrame(
                id='mygtfsxm:FULLW',
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mygtfsxm',
                            xmlns='mygtfsxm',
                            xmlns_url='http://www.demoagency.com/',
                            description=MultilingualString(
                                content=[
                                    'Demo Agency',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mygtfsxm'
                    )
                ),
                content_validity_conditions=ValidityConditionsRelStructure(
                    choice=[
                        AvailabilityCondition(
                            id='FULLW-2007-06-04',
                            version='any',
                            from_date=XmlDateTime(2007, 6, 4, 0, 0, 0),
                            to_date=XmlDateTime(2007, 6, 4, 23, 59, 59),
                            is_available=False
                        ),
                        AvailabilityCondition(
                            id='FULLW-2007-06-08',
                            version='any',
                            from_date=XmlDateTime(2007, 6, 8, 0, 0, 0),
                            to_date=XmlDateTime(2007, 6, 8, 23, 59, 59),
                            is_available=True
                        ),
                    ]
                )
            ),
        ]
    )
)
