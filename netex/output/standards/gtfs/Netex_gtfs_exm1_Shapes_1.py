from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_string import LineString
from netex.models.link_sequence_projection import LinkSequenceProjection
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.pos import Pos
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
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
            'Example of GTFS Shape data  shapes.txt file)',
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
                    )
                ),
                vehicle_journeys=JourneysInFrameRelStructure(
                    choice=[
                        ServiceJourney(
                            id='mygtfsxm:AB2o',
                            version='any',
                            link_sequence_projection_ref_or_link_sequence_projection=LinkSequenceProjection(
                                id='mygtfsxm:AB2o',
                                version='any',
                                points_or_line_string=LineString(
                                    id='AB2o',
                                    srs_name='WGS84',
                                    pos_or_point_property_or_pos_list=[
                                        Pos(
                                            value=[
                                                53.0,
                                                1.0,
                                            ]
                                        ),
                                        Pos(
                                            value=[
                                                53.1,
                                                1.1,
                                            ]
                                        ),
                                        Pos(
                                            value=[
                                                53.2,
                                                1.2,
                                            ]
                                        ),
                                    ]
                                )
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:CITY',
                            version='any',
                            link_sequence_projection_ref_or_link_sequence_projection=LinkSequenceProjection(
                                id='mygtfsxm:CITY',
                                version='any',
                                points_or_line_string=LineString(
                                    id='CITY',
                                    srs_name='WGS84',
                                    pos_or_point_property_or_pos_list=[
                                        Pos(
                                            value=[
                                                53.0,
                                                1.0,
                                            ]
                                        ),
                                        Pos(
                                            value=[
                                                53.1,
                                                1.1,
                                            ]
                                        ),
                                        Pos(
                                            value=[
                                                53.2,
                                                1.2,
                                            ]
                                        ),
                                    ]
                                )
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
