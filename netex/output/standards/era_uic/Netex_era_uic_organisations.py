from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operator import Operator
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.transport_organisation_version_structure import TransportOrganisationVersionStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 8, 8, 16, 3, 25, 362000000, 120),
    participant_ref=ParticipantRef(
        value='TAP'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ResourceFrame(
                id='tap:rf',
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='tap',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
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
                organisations=OrganisationsInFrameRelStructure(
                    organisation_dummy_or_transport_organisation_dummy=[
                        Operator(
                            id='tap:1080',
                            version='any',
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
                            organisation_type=[
                                OrganisationTypeEnumeration.RAIL_OPERATOR,
                            ],
                            address=TransportOrganisationVersionStructure.Address(
                                street=MultilingualString(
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
                            id='tap:3012',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Bodensee-Schiffsbetriebe GmbH',
                                ]
                            ),
                            short_name=MultilingualString(
                                content=[
                                    'BSB',
                                ]
                            ),
                            organisation_type=[
                                OrganisationTypeEnumeration.RAIL_OPERATOR,
                            ],
                            address=TransportOrganisationVersionStructure.Address(
                                street=MultilingualString(
                                    content=[
                                        'Hafenstrasse 6',
                                    ]
                                ),
                                town=MultilingualString(
                                    content=[
                                        'Konstanz',
                                    ]
                                ),
                                post_code='78462'
                            )
                        ),
                        Operator(
                            id='tap:3076',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Connex Verkehr Deutschland',
                                ]
                            ),
                            short_name=MultilingualString(
                                content=[
                                    'Connex Dld',
                                ]
                            ),
                            organisation_type=[
                                OrganisationTypeEnumeration.RAIL_OPERATOR,
                            ],
                            address=TransportOrganisationVersionStructure.Address(
                                street=MultilingualString(
                                    content=[
                                        'Georgenstrasse 22',
                                    ]
                                ),
                                town=MultilingualString(
                                    content=[
                                        'Berlin',
                                    ]
                                ),
                                post_code='10117'
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
