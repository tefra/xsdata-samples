from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.authority import Authority
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.site_frame import SiteFrame
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 7, 7, 16, 7, 7, 0, 0),
    participant_ref=ParticipantRef(
        value='RUT'
    ),
    description=MultilingualString(
        content=[
            'Example of alternative stop names',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:CompositeFrame',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2013, 4, 7, 0, 0, 0)
                    ),
                ],
                created=XmlDateTime(2016, 7, 7, 16, 7, 7, 0, 0),
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='nhr',
                            xmlns='NHR',
                            xmlns_url='http://www.rutebanken.no/stoppestedregister'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='RUT:ResourceFrame',
                            version='any',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='RUT:Company:Ruter',
                                        version='any',
                                        company_number='00000000',
                                        name=MultilingualString(
                                            content=[
                                                'Nasjonalt stoppestedregister',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'RUTER AS',
                                            ]
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.AUTHORITY,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='RUT:SiteFrame',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NHR:StopPlace:Nationaltheatret',
                                        version='any',
                                        name=MultilingualString(
                                            lang='nob',
                                            content=[
                                                'Nationaltheatret',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        lang='nob',
                                                        content=[
                                                            'Nasjonalteateret',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='eng',
                                                        content=[
                                                            'National theatre',
                                                        ]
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
            ),
        ]
    )
)
