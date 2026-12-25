from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.frequency_groups_rel_structure import FrequencyGroupsRelStructure
from netex.models.headway_journey_group import HeadwayJourneyGroup
from netex.models.journey_frequency_group_version_structure import JourneyFrequencyGroupVersionStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.template_service_journey import TemplateServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2011, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GTFS Journey Frequency data  (frequencies.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            TimetableFrame(
                id='mygtfsxm:DTA',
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
                    ),
                    default_currency='USD'
                ),
                vehicle_journeys=JourneysInFrameRelStructure(
                    choice=[
                        TemplateServiceJourney(
                            id='mygtfsxm:STBA',
                            version='any',
                            description=MultilingualString(
                                content=[
                                    'STBA,6:00:00,22:00:00,1800',
                                ]
                            ),
                            departure_time=XmlTime(6, 0, 0, 0),
                            frequency_groups=FrequencyGroupsRelStructure(
                                choice=[
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:STBA-06:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(6, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(22, 0, 0, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M"),
                                        maximum_headway_interval=XmlDuration("PT30M")
                                    ),
                                ]
                            )
                        ),
                        TemplateServiceJourney(
                            id='mygtfsxm:CITY1',
                            version='any',
                            departure_time=XmlTime(6, 0, 0, 0),
                            frequency_groups=FrequencyGroupsRelStructure(
                                choice=[
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY1-06:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(6, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(7, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY1-08:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(8, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(9, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT10M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY1-10:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(10, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(15, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY1-16:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(16, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(18, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT10M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY1-19:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(19, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(22, 0, 0, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
                                    ),
                                ]
                            )
                        ),
                        TemplateServiceJourney(
                            id='mygtfsxm:CITY2',
                            version='any',
                            departure_time=XmlTime(6, 0, 0, 0),
                            frequency_groups=FrequencyGroupsRelStructure(
                                choice=[
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY2-06:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(6, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(7, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY2-08:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(8, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(9, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT10M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY2-10:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(10, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(15, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY2-16:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(16, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(18, 59, 59, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT10M")
                                    ),
                                    HeadwayJourneyGroup(
                                        id='mygtfsxm:CITY2-19:00:00',
                                        version='any',
                                        choice=[
                                            JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                value=XmlTime(19, 0, 0, 0)
                                            ),
                                            JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                value=XmlTime(22, 0, 0, 0)
                                            ),
                                        ],
                                        scheduled_headway_interval=XmlDuration("PT30M")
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
