from netex.models.access_mode_enumeration import AccessModeEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.external_object_ref_structure import ExternalObjectRefStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.line import Line
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale import Locale
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.service_frame import ServiceFrame
from netex.models.telecabin_submode import TelecabinSubmode
from netex.models.telecabin_submode_enumeration import TelecabinSubmodeEnumeration
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.transport_submode import TransportSubmode
from netex.models.user_type_enumeration import UserTypeEnumeration
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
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
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='acs:CAL_02',
                                version='any',
                                from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        TimetableFrameRef(
                            value='REQUEST',
                            ref='acs:TimetableFrameTIM_23_O'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple timetable frame with two journeys and service calendar',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='acs:ACS@Line_24',
                version='1.0',
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mybus'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:ACS@Line_24@Network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
                                ]
                            ),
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
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='acs:ACS@Common_Resources'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:LN_24',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha to Charley',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 24',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='24'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='acs:ACS'
                                        ),
                                        external_product_category_ref=ExternalObjectRefStructure(
                                            value='',
                                            ref='elderlyTaxi'
                                        ),
                                        access_modes=[
                                            AccessModeEnumeration.FOOT,
                                            AccessModeEnumeration.BICYCLE,
                                            AccessModeEnumeration.SCOOTER,
                                        ],
                                        restricted_line=True,
                                        user_types=[
                                            UserTypeEnumeration.CHILD,
                                            UserTypeEnumeration.ADULT,
                                            UserTypeEnumeration.ANIMAL,
                                        ]
                                    ),
                                    Line(
                                        id='myski:LN_1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Ski la Haute',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 1',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.CABLEWAY,
                                        transport_submode=TransportSubmode(
                                            choice=TelecabinSubmode(
                                                value=TelecabinSubmodeEnumeration.DRAG_LIFT
                                            )
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='1'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='acs:ACS'
                                        ),
                                        external_product_category_ref=ExternalObjectRefStructure(
                                            value='',
                                            ref='ski'
                                        ),
                                        access_modes=[
                                            AccessModeEnumeration.SKI,
                                            AccessModeEnumeration.BICYCLE,
                                        ],
                                        restricted_line=True
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='acs:ACS@Common_Resources',
                            version='1.0',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='acs',
                                        xmlns='acs',
                                        xmlns_url='http://autocarssuperbe.fr',
                                        description=MultilingualString(
                                            content=[
                                                'Service data ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='acs'
                                )
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='acs:ACS',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Autocars superbe',
                                            ]
                                        ),
                                        locale=Locale(
                                            default_language='fr'
                                        ),
                                        contact_details=ContactStructure(
                                            phone='+33-1-675-9876',
                                            url='http://autocarssuperbe.fr'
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
