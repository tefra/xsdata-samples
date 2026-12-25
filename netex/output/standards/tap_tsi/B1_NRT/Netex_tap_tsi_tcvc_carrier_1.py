from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.delta import Delta
from netex.models.delta_value import DeltaValue
from netex.models.delta_values_rel_structure import DeltaValuesRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operator import Operator
from netex.models.operator_activities_enumeration import OperatorActivitiesEnumeration
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisation_version_structure import OrganisationVersionStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref import ResponsibilitySetRef
from netex.models.responsibility_sets_rel_structure import ResponsibilitySetsRelStructure
from netex.models.simple_object_ref_structure import SimpleObjectRefStructure
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.trace import Trace
from netex.models.traces_rel_structure import TracesRelStructure
from netex.models.transport_organisation_version_structure import TransportOrganisationVersionStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_of_object_ref_structure import VersionOfObjectRefStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    description=MultilingualString(
        content=[
            'Simple Carrier example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:CF001',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='tap:CF001',
                                version='01',
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2014, 1, 1, 0, 0, 0, 0, 0),
                                is_available=True
                            ),
                        ]
                    ),
                ],
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='zbt',
                            xmlns_url='http://www.era.eu/ru',
                            description=MultilingualString(
                                content=[
                                    'TAP TSI location ',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='tap:Resp01',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2001, 1, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            traces=TracesRelStructure(
                                trace=[
                                    Trace(
                                        object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClass.OPERATOR,
                                            version='05',
                                            ref='tap:0058'
                                        ),
                                        changed_at=XmlDateTime(2013, 6, 1, 0, 0, 0),
                                        changed_by='Stefan>',
                                        delta=Delta(
                                            from_version_ref=SimpleObjectRefStructure(
                                                value='',
                                                ref='tap:04'
                                            ),
                                            to_version_ref=SimpleObjectRefStructure(
                                                value='',
                                                ref='tap:05'
                                            ),
                                            modification=ModificationEnumeration.REVISE,
                                            delta_values=DeltaValuesRelStructure(
                                                delta_value=[
                                                    DeltaValue(
                                                        modification=ModificationEnumeration.REVISE,
                                                        value_name='Name',
                                                        old_value='Armenian Railway',
                                                        new_value='Armenian RailwayCJSC'
                                                    ),
                                                    DeltaValue(
                                                        modification=ModificationEnumeration.REVISE,
                                                        value_name='Address/PostCode',
                                                        old_value='370004',
                                                        new_value='370005'
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                    Trace(
                                        object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClass.OPERATOR,
                                            version='01',
                                            ref='tap:0003'
                                        ),
                                        changed_at=XmlDateTime(2013, 6, 1, 0, 0, 0),
                                        changed_by='Stefan>',
                                        description=MultilingualString(
                                            content=[
                                                'Example addition of new element ',
                                            ]
                                        ),
                                        delta=Delta(
                                            to_version_ref=SimpleObjectRefStructure(
                                                value='',
                                                ref='tap:01'
                                            ),
                                            modification=ModificationEnumeration.NEW
                                        )
                                    ),
                                    Trace(
                                        object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClass.OPERATOR,
                                            version='04',
                                            ref='tap:9565'
                                        ),
                                        changed_at=XmlDateTime(2013, 6, 1, 0, 0, 0),
                                        changed_by='Stefan>',
                                        description=MultilingualString(
                                            content=[
                                                'Example deletion  of  element ',
                                            ]
                                        ),
                                        delta=Delta(
                                            from_version_ref=SimpleObjectRefStructure(
                                                value='',
                                                ref='tap:04'
                                            ),
                                            to_version_ref=SimpleObjectRefStructure(
                                                value='',
                                                ref='tap:04'
                                            ),
                                            modification=ModificationEnumeration.DELETE
                                        )
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='tap:0003',
                                        version='01',
                                        public_code=PublicCodeStructure(
                                            value='UIC'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'International Union of Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'UIC',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0006',
                                        version='01',
                                        public_code=PublicCodeStructure(
                                            value='ZTB'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'STENA Line Bv',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'STENA Line Bv',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='1080',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2012, 12, 9, 0, 0, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 24, 0, 0, 0, 0)
                                            ),
                                        ],
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Deutsche Bahn AG',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'DB AG',
                                            ]
                                        ),
                                        own_responsibility_sets=ResponsibilitySetsRelStructure(
                                            responsibility_set_ref_or_responsibility_set=[
                                                ResponsibilitySet(
                                                    id='tap:1080',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Data Management',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        address=TransportOrganisationVersionStructure.Address(
                                            country_name=MultilingualString(
                                                content=[
                                                    'Deutschland',
                                                ]
                                            ),
                                            address_line1=MultilingualString(
                                                content=[
                                                    'Potsdamer Platz 2',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Berlin',
                                                ]
                                            ),
                                            post_code='10785'
                                        )
                                    ),
                                    Operator(
                                        id='1980',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2012, 12, 9, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 24, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='01',
                                        responsibility_set_ref_attribute='1080',
                                        name=MultilingualString(
                                            content=[
                                                'Omnibusverkehr Franken GmbH',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'OVF',
                                            ]
                                        ),
                                        delegated_responsibility_sets=ResponsibilitySetsRelStructure(
                                            responsibility_set_ref_or_responsibility_set=[
                                                ResponsibilitySetRef(
                                                    value='',
                                                    version='any',
                                                    ref='tap:0010'
                                                ),
                                            ]
                                        ),
                                        address=TransportOrganisationVersionStructure.Address(
                                            country_name=MultilingualString(
                                                content=[
                                                    'Deutschland',
                                                ]
                                            ),
                                            address_line1=MultilingualString(
                                                content=[
                                                    'Nelson-Mandela-Platz 22',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Nuernberg',
                                                ]
                                            ),
                                            post_code='90459'
                                        )
                                    ),
                                    Operator(
                                        id='tap:0010',
                                        version='01',
                                        responsibility_set_ref_attribute='tap:1080',
                                        public_code=PublicCodeStructure(
                                            value='VR'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Finnish State Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Finnish State Railways',
                                            ]
                                        ),
                                        delegated_responsibility_sets=ResponsibilitySetsRelStructure(
                                            responsibility_set_ref_or_responsibility_set=[
                                                ResponsibilitySet(
                                                    id='tap:0010',
                                                    version='any',
                                                    roles=ResponsibilityRoleAssignmentsRelStructure(
                                                        responsibility_role_assignment=[
                                                            ResponsibilityRoleAssignment(
                                                                id='tap:0010',
                                                                version='any',
                                                                stakeholder_role_type=[
                                                                    StakeholderRoleTypeEnumeration.OPERATION,
                                                                ],
                                                                responsible_organisation_ref=OrganisationRefStructure(
                                                                    value='',
                                                                    ref='tap:0020'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0015',
                                        version='01',
                                        public_code=PublicCodeStructure(
                                            value='Eurostar'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Eurostar',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Eurostar',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0020',
                                        version='03',
                                        public_code=PublicCodeStructure(
                                            value='RZD'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Russian Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Russian Railways',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0058',
                                        version='05',
                                        public_code=PublicCodeStructure(
                                            value='ARM'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Armenian Railway CJSC',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Russian Railways',
                                            ]
                                        ),
                                        status=True,
                                        validity_period=OrganisationVersionStructure.ValidityPeriod(
                                            from_date=XmlDateTime(1999, 6, 1, 0, 0, 0)
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.AM
                                        ),
                                        address=TransportOrganisationVersionStructure.Address(
                                            address_line1=MultilingualString(
                                                content=[
                                                    '50, rue Tigran Metge',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Yerevan',
                                                ]
                                            ),
                                            post_code='370005'
                                        ),
                                        operator_activities=[
                                            OperatorActivitiesEnumeration.PASSENGER,
                                            OperatorActivitiesEnumeration.FREIGHT,
                                            OperatorActivitiesEnumeration.INFRASTRUCTURE,
                                        ],
                                        customer_service_contact_details=ContactStructure(
                                            contact_person=MultilingualString(
                                                content=[
                                                    'Mr V. Badalyan',
                                                ]
                                            )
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
