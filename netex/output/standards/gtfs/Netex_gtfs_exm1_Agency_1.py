from netex.models.authority import Authority
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.locale import Locale
from netex.models.multilingual_string import MultilingualString
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GTFS Agency  data',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ResourceFrame(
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
                organisations=OrganisationsInFrameRelStructure(
                    organisation_dummy_or_transport_organisation_dummy=[
                        Authority(
                            id='DTA',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Demo Transit Authority',
                                ]
                            ),
                            locale=Locale(
                                time_zone='America/Los_Angeles',
                                default_language='en'
                            ),
                            contact_details=ContactStructure(
                                phone='1-212-675-9876',
                                url='http://google.com'
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
