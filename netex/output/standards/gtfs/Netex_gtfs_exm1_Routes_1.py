from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.line import Line
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.mode_ref import ModeRef
from netex.models.mode_refs_rel_structure import ModeRefsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.presentation_structure import PresentationStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.service_frame import ServiceFrame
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
            'Example of GTFS Line data  (routes.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ServiceFrame(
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
                lines=LinesInFrameRelStructure(
                    line_dummy=[
                        Line(
                            id='mygtfsxm:AB',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Airport - Bullfrog',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'From Airport to Bullfrog',
                                ]
                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            url='http://www.demoagency.org/ab',
                            public_code=PublicCodeStructure(
                                value='10'
                            ),
                            operator_ref=OperatorRef(
                                value='',
                                ref='mygtfsxm:Operator:DTA'
                            ),
                            other_modes=ModeRefsRelStructure(
                                mode_ref=[
                                    ModeRef(
                                        value='',
                                        ref='railReplacementBus',
                                        mode=AllPublicTransportModesEnumeration.BUS
                                    ),
                                ]
                            ),
                            presentation=PresentationStructure(
                                colour=b'\x00\xff\xff',
                                text_colour=b'\x00\xff\xff'
                            )
                        ),
                        Line(
                            id='mygtfsxm:BFC',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Bullfrog - Furnace Creek Resort',
                                ]
                            ),
                            description=MultilingualString(

                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            url='http://www.demoagency.org/bfc',
                            public_code=PublicCodeStructure(
                                value='20'
                            ),
                            operator_ref=OperatorRef(
                                value='',
                                ref='mygtfsxm:Operator:DTA'
                            ),
                            presentation=PresentationStructure(
                                colour=b'\x01\xff\xff',
                                text_colour=b'\x01\xff\xff'
                            )
                        ),
                        Line(
                            id='mygtfsxm:STBA',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Stagecoach - Airport Shuttle',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'Shuttle service to airport',
                                ]
                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            url='http://www.demoagency.org/stba',
                            public_code=PublicCodeStructure(
                                value='30'
                            ),
                            operator_ref=OperatorRef(
                                value='',
                                ref='mygtfsxm:Operator:DTA'
                            ),
                            presentation=PresentationStructure(
                                colour=b'\x02\xff\xff',
                                text_colour=b'\x02\xff\xff'
                            )
                        ),
                        Line(
                            id='mygtfsxm:CITY',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'City',
                                ]
                            ),
                            description=MultilingualString(

                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            url='http://www.demoagency.org/city',
                            public_code=PublicCodeStructure(
                                value='40'
                            ),
                            operator_ref=OperatorRef(
                                value='',
                                ref='mygtfsxm:Operator:DTA'
                            ),
                            presentation=PresentationStructure(
                                colour=b'\x03\xff\xff',
                                text_colour=b'\x03\xff\xff'
                            )
                        ),
                        Line(
                            id='mygtfsxm:AAMV',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Airport - Amargosa Valley',
                                ]
                            ),
                            description=MultilingualString(

                            ),
                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                            url='http://www.demoagency.org/aamv',
                            public_code=PublicCodeStructure(
                                value='50'
                            ),
                            operator_ref=OperatorRef(
                                value='',
                                ref='mygtfsxm:Operator:DTA'
                            ),
                            presentation=PresentationStructure(
                                colour=b'\x04\xff\xff',
                                text_colour=b'\x04\xff\xff'
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
