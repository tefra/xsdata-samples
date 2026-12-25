from netex.models.block_ref import BlockRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.destination_display_view import DestinationDisplayView
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_pattern_view import JourneyPatternView
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_ref import LineRef
from netex.models.link_sequence_projection_ref import LinkSequenceProjectionRef
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.route_view import RouteView
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.value_set import ValueSet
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
            'Example of GTFS Service Journey data  (trips.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mygtfsxm:DTA',
                version='1',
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
                        Codespace(
                            id='gtfs',
                            xmlns='gtfs',
                            xmlns_url='http://www.google.com/transit/gtfs',
                            description=MultilingualString(
                                content=[
                                    'GTFS code values',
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
                frames=FramesRelStructure(
                    common_frame=[
                        TimetableFrame(
                            id='mygtfsxm:DTA',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='mygtfsxm:AB1',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mygtfsxm:1'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AB'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:0'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Bullfrog',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:AB2',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mygtfsxm:2'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AB'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:1'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Airport',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:STBA',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:STBA'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'Shuttle',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:CITY1',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:CITY'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:0'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'None',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:CITY2',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:CITY'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:1'
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:BFC1',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mygtfsxm:1'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:BFC'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:0'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Furnace Creek Resort',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:BFC2',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:FULLW'
                                                ),
                                            ]
                                        ),
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mygtfsxm:2'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:BFC'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:1'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Bullfrog',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:AAMV1',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:WE'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AAMV'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:0'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Amargosa Valley',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:AAMV2',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:WE'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AAMV'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:1'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Airport',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:AAMV3',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:WE'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AAMV'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:0'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Amargosa Valley',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                    ServiceJourney(
                                        id='mygtfsxm:AAMV4',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='mygtfsxm:WE'
                                                ),
                                            ]
                                        ),
                                        choice=LineRef(
                                            value='',
                                            ref='mygtfsxm:AAMV'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            route_ref_or_route_view=RouteView(
                                                link_sequence_projection_ref=LinkSequenceProjectionRef(
                                                    value='',
                                                    ref='mygtfsxm:SequenceProjection:16.76218'
                                                )
                                            ),
                                            direction_ref_or_direction_view=DirectionRef(
                                                value='',
                                                version='gtfs:1.5',
                                                ref='gtfs:1'
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                name=MultilingualString(
                                                    content=[
                                                        'to Airport',
                                                    ]
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='gtfs:GTFS',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'GTFS Built in values',
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='gtfs:GTFS_Directions',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Directions',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                Direction(
                                                    id='gtfs:0',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Direction 0',
                                                        ]
                                                    )
                                                ),
                                                Direction(
                                                    id='gtfs:1',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Direction 1',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.DIRECTION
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
