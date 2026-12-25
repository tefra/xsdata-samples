from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.publication_delivery import PublicationDelivery
from netex.models.version import Version
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.versions_rel_structure import VersionsRelStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2023, 11, 3, 16, 57, 17, 545810000),
    participant_ref=ParticipantRef(
        value='NDOV'
    ),
    description=MultilingualString(
        content=[
            'NeTEx export',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='Test:CompositeFrame:Test',
                version='1.0',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='Test:Codespace:Test',
                            xmlns='Test',
                            xmlns_url='http://test',
                            description=MultilingualString(
                                content=[
                                    'Test',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='Test:Codespace:Test'
                    )
                ),
                versions=VersionsRelStructure(
                    version_ref_or_version=[
                        Version(
                            id='Test:Version:1.0',
                            version='1.0',
                            private_codes=PrivateCodes(
                                private_code=[
                                    PrivateCode(
                                        value='world',
                                        type_value='hello'
                                    ),
                                    PrivateCode(
                                        value='world',
                                        type_value='new'
                                    ),
                                ]
                            ),
                            start_date=XmlDateTime(2023, 1, 1, 0, 0, 0),
                            end_date=XmlDateTime(2024, 1, 1, 0, 0, 0)
                        ),
                    ]
                )
            ),
        ]
    ),
    version='ntx:1.1'
)
