from netex.models.access_mode_enumeration import AccessModeEnumeration
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.booking_arrangement import BookingArrangement
from netex.models.booking_arrangements_rel_structure import BookingArrangementsRelStructure
from netex.models.bus_submode import BusSubmode
from netex.models.bus_submode_enumeration import BusSubmodeEnumeration
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.infrastructure_frame_ref import InfrastructureFrameRef
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.line import Line
from netex.models.line_type_enumeration import LineTypeEnumeration
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.presentation_structure import PresentationStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purchase_moment_enumeration import PurchaseMomentEnumeration
from netex.models.rail_submode import RailSubmode
from netex.models.rail_submode_enumeration import RailSubmodeEnumeration
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.transport_submode import TransportSubmode
from netex.models.user_type_enumeration import UserTypeEnumeration
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=EmptyType2.VALUE,
                    choice_1=[
                        InfrastructureFrameRef(
                            value='REQUEST',
                            ref='mybus:ifwkf001'
                        ),
                        ServiceFrameRef(
                            value='REQUEST',
                            ref='mybus:ntwkf001'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P7D"),
    description=MultilingualString(
        content=[
            'Netex basic Versioning Example Step 05',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mybus:SVC_01@composite',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                        Codespace(
                            id='hde',
                            xmlns='hde',
                            xmlns_url='http://www.halt.de/',
                            description=MultilingualString(
                                content=[
                                    'Stop data  data',
                                ]
                            )
                        ),
                        Codespace(
                            id='gis',
                            xmlns='gis',
                            xmlns_url='http://www.gisdata.com/data',
                            description=MultilingualString(
                                content=[
                                    'GIS   data',
                                ]
                            )
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:LineClassiifactionExample',
                            version='1.0',
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:0066',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Private School bus Line',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        transport_submode=TransportSubmode(
                                            choice=BusSubmode(
                                                value=BusSubmodeEnumeration.SCHOOL_BUS
                                            )
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='SB11'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='mybus:Org_TL001',
                                            version_ref='EXTERNAL'
                                        ),
                                        line_type=LineTypeEnumeration.LOCAL,
                                        restricted_line=True,
                                        user_types=[
                                            UserTypeEnumeration.SCHOOL_PUPIL,
                                        ],
                                        monitored=True,
                                        presentation=PresentationStructure(
                                            colour_name='yellow'
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='mybus:0066',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='mybus:0066',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        booking_arrangements=BookingArrangementsRelStructure(
                                            booking_arrangement_ref_or_booking_arrangement=[
                                                BookingArrangement(
                                                    id='mybus:0066',
                                                    version='any',
                                                    booking_contact=ContactStructure(
                                                        contact_person=MultilingualString(
                                                            content=[
                                                                'Miss S. Place',
                                                            ]
                                                        ),
                                                        email='busbook@bigschool.edu',
                                                        phone='+331234567'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Line(
                                        id='morail:05',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Motor rail Line 5',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        transport_submode=TransportSubmode(
                                            choice=RailSubmode(
                                                value=RailSubmodeEnumeration.CAR_TRANSPORT_RAIL_SERVICE
                                            )
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='MOTORAIL5'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='mybus:Org_TL001',
                                            version_ref='EXTERNAL'
                                        ),
                                        line_type=LineTypeEnumeration.LONG_DISTANCE,
                                        access_modes=[
                                            AccessModeEnumeration.MOTORCYCLE,
                                            AccessModeEnumeration.CAR,
                                        ],
                                        presentation=PresentationStructure(
                                            colour_name='blue'
                                        ),
                                        payment_methods=[
                                            PaymentMethodEnumeration.CREDIT_CARD,
                                            PaymentMethodEnumeration.DEBIT_CARD,
                                            PaymentMethodEnumeration.EPAY_DEVICE,
                                            PaymentMethodEnumeration.MOBILE_APP,
                                        ],
                                        purchase_moment=[
                                            PurchaseMomentEnumeration.IN_ADVANCE_ONLY,
                                        ]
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
