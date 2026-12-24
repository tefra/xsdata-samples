from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.object_filter_by_value_structure import ObjectFilterByValueStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_calendar_frame_ref import ServiceCalendarFrameRef
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.site_frame import SiteFrame
from netex.models.timetable_frame import TimetableFrame
from netex.models.transport_organisation_refs_rel_structure import TransportOrganisationRefsRelStructure
from netex.models.transport_organisation_version_structure import TransportOrganisationVersionStructure
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 1, 11, 16, 4, 26),
    participant_ref=ParticipantRef(
        value='DK'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2022, 1, 11, 16, 4, 26),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=EmptyType2.VALUE,
                    choice_1=[
                        NetworkFilterByValueStructure(
                            object_references=ObjectFilterByValueStructure.ObjectReferences(
                                choice=[
                                    TypeOfFrameRef(
                                        value='',
                                        ref='epip:EU_PI_LINE_OFFER',
                                        version_ref='1.0'
                                    ),
                                    LineRef(
                                        value='',
                                        version='1641913466',
                                        ref='DK::Line:25294::'
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
            ]
        )
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='DK::CompositeFrame_EU_PI_LINE_OFFER:AR-000087-021',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2022, 1, 11, 0, 0, 0),
                        to_date=XmlDateTime(2022, 3, 30, 0, 0, 0)
                    ),
                ],
                version='1641913466',
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='epip:EU_PI_LINE_OFFER',
                    version_ref='1.0'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='epip_data',
                            xmlns='epd',
                            xmlns_url='http://netex-cen.eu/epip_data',
                            description=MultilingualString(
                                content=[
                                    'EPIP data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='epip_data'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        ref='epip_data:DataSource:General'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        version='1641913466',
                        ref='DK::ResponsibilitySet:120::'
                    ),
                    default_locale=LocaleStructure(
                        time_zone='Europe/Berlin',
                        default_language='ENGLISH-US'
                    ),
                    default_location_system='urn:ogc:def:crs:EPSG::4326'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='DK::ResourceFrame_EU_PI_COMMON:AR-000087-021',
                            version='1641913466',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='epip:EU_PI_COMMON',
                                version_ref='1.0'
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='epip_data:DataSource:General',
                                        version='1641913466',
                                        name=MultilingualString(
                                            content=[
                                                'DK',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='DK::ResponsibilitySet:120::',
                                        version='1641913466',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='DK::ResponsibilityRoleAssignment:120::',
                                                    version='1641913466',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='1641913466',
                                                        ref='DK::Authority:516::'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='DK::Authority:516::',
                                        version='1641913466',
                                        public_code=PublicCodeStructure(
                                            value='AR'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Arriva',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'AR',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'Arriva',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            phone='+45 70277482'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.AUTHORITY,
                                        ],
                                        address=TransportOrganisationVersionStructure.Address(
                                            id='DK::Address:240::',
                                            version='1641913466'
                                        )
                                    ),
                                    Operator(
                                        id='DK::Operator:306::',
                                        version='1641913466',
                                        public_code=PublicCodeStructure(
                                            value='Arriva'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Arriva tog',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Arriva',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'Arriva tog',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            url='http://www.mitarriva.dk'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
                                        ],
                                        address=TransportOrganisationVersionStructure.Address(
                                            id='DK::Address:241::',
                                            version='1641913466'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='DK::ServiceCalendarFrame_EU_PI_CALENDAR:AR-000087-021',
                            version='1641913466',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='epip:EU_PI_CALENDAR',
                                version_ref='1.0'
                            ),
                            service_calendar=ServiceCalendar(
                                id='DK::ServiceCalendar:120::',
                                version='1641913466',
                                from_date=XmlDate(2022, 1, 11),
                                to_date=XmlDate(2022, 3, 30)
                            )
                        ),
                        ServiceFrame(
                            id='DK::ServiceFrame_EU_PI_NETWORK:AR-000087-021',
                            version='1641913466',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='epip:EU_PI_NETWORK',
                                version_ref='1.0'
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='DK::Line:25294::',
                                        version='1641913466',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='021'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Arriva',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                '021',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='Arriva'
                                        ),
                                        authority_ref=AuthorityRef(
                                            value='',
                                            version='1641913466',
                                            ref='DK::Authority:516::'
                                        ),
                                        additional_operators=TransportOrganisationRefsRelStructure(
                                            transport_organisation_ref=[
                                                OperatorRef(
                                                    value='',
                                                    version='1641913466',
                                                    ref='DK::Operator:306::'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='DK::SiteFrame_EU_PI_STOP:AR-000087-021',
                            version='1641913466',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='epip:EU_PI_STOP',
                                version_ref='1.0'
                            )
                        ),
                        TimetableFrame(
                            id='DK::TimetableFrame_EU_PI_TIMETABLE:AR-000087-021',
                            version='1641913466',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='epip:EU_PI_TIMETABLE',
                                version_ref='1.0'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1641913466',
                                        ref='DK::ServiceFrame_EU_PI_NETWORK:AR-000087-021'
                                    ),
                                    ServiceCalendarFrameRef(
                                        value='',
                                        version='1641913466',
                                        ref='DK::ServiceCalendarFrame_EU_PI_CALENDAR:AR-000087-021'
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    ),
    version='ntx:1.1'
)
