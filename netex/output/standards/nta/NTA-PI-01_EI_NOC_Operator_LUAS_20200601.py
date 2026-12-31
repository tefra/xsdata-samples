from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network_filter_by_value_group_places import NetworkFilterByValueGroupPlaces
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_request_policy_structure import NetworkFrameRequestPolicyStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.output_detail_enumeration import OutputDetailEnumeration
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.transport_organisation_group_address import TransportOrganisationGroupAddress
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2019, 12, 17, 9, 30, 46, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2019, 12, 17, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        description=MultilingualString(
            content=[
                'Request for CWW Lie 86',
            ]
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='r1',
                                version='any',
                                from_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    type_of_frame_ref=TypeOfFrameRef(
                        value='',
                        ref='eix:EI:NTA:TypeOfFrame_EI_PI_NETWORK_OFFER:EIRE_NP'
                    ),
                    choice_1=[
                        NetworkFilterByValueStructure(
                            places=NetworkFilterByValueGroupPlaces(
                                choice=[
                                    TopographicPlaceRef(
                                        value='',
                                        ref='ei'
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
            ]
        ),
        request_policy=NetworkFrameRequestPolicyStructure(
            request_detail=[
                OutputDetailEnumeration.ALL_WITH_XREF,
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='epd:NTA:LUAS_CompositeFrame_EI_PI_LINE_OFFER:LUAS:op',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2019, 1, 1, 0, 0, 0, 0, 0)
                    ),
                ],
                data_source_ref_attribute='op:Transdev',
                version='1',
                responsibility_set_ref_attribute='op:Operator_timetable_data',
                name=MultilingualString(
                    content=[
                        'Sample extract of an Irish  Operator  data encoded  in NeTEx',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='eix:EI:NTA:TypeOfFrame_EI_PI_LINE_OFFER:EIRE_NP',
                    version_ref='eix:v1.0'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        CodespaceRef(
                            value='',
                            ref='op_data'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='op_data'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        version='op:1.0',
                        ref='op:Transdev'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        version='op:1.0',
                        ref='op:Operator_timetable_data'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='epd:NTA:LUAS_CompositeFrame_EI_PI_COMMON:LUAS:op',
                            version='op:1.0',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:EI:NTA:TypeOfFrame_EI_PI_COMMON:EIRE_NP',
                                version_ref='fxc:v1.0'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='op_data',
                                        xmlns='stg',
                                        xmlns_url='http:///www.transdevireland.ie/timetable',
                                        description=MultilingualString(
                                            content=[
                                                'Stage coach TXC  data ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='op:Transdev',
                                        version='op:1.0',
                                        email='data@http://www.transdevireland.ie/'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='op:Operator_timetable_data',
                                        version='op:1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='op:Operator_stop_data',
                                                    version='op:1.04',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OTHER,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='noc:01'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='noc:01',
                                        changed=XmlDateTime(2015, 8, 13, 10, 17, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bus Éireann',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'BE',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'Bus Éireann',
                                            ]
                                        ),
                                        trading_name=MultilingualString(
                                            content=[
                                                'BE',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            email='info@luas.ie',
                                            phone='1850 300 604'
                                        ),
                                        address=TransportOrganisationGroupAddress(
                                            id='noc:TII',
                                            version='2',
                                            address_line1=MultilingualString(
                                                content=[
                                                    'Connex / Luas Depot',
                                                ]
                                            ),
                                            street=MultilingualString(
                                                content=[
                                                    'Railway Terrace',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Broadstone',
                                                ]
                                            ),
                                            suburb=MultilingualString(
                                                content=[
                                                    'Red Cow',
                                                ]
                                            ),
                                            post_code=' D22 C5P3',
                                            postal_region='Dublin 7',
                                            province=MultilingualString(
                                                content=[
                                                    'Dublin',
                                                ]
                                            )
                                        ),
                                        primary_mode=AllModesEnumeration.TRAM,
                                        customer_service_contact_details=ContactStructure(
                                            email='info@luas.ie',
                                            phone='1850 300 604'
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
