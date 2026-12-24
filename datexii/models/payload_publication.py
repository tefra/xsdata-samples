from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PayloadPublication:
    feed_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "feedDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    feed_type: str | None = field(
        default=None,
        metadata={
            "name": "feedType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    publication_time: XmlDateTime = field(
        metadata={
            "name": "publicationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    publication_creator: InternationalIdentifier = field(
        metadata={
            "name": "publicationCreator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    payload_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_payloadPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    lang: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    model_base_version: str = field(
        init=False,
        default="3",
        metadata={
            "name": "modelBaseVersion",
            "type": "Attribute",
            "required": True,
        },
    )
    extension_name: str | None = field(
        default=None,
        metadata={
            "name": "extensionName",
            "type": "Attribute",
        },
    )
    extension_version: str | None = field(
        default=None,
        metadata={
            "name": "extensionVersion",
            "type": "Attribute",
        },
    )
    profile_name: str | None = field(
        default=None,
        metadata={
            "name": "profileName",
            "type": "Attribute",
        },
    )
    profile_version: str | None = field(
        default=None,
        metadata={
            "name": "profileVersion",
            "type": "Attribute",
        },
    )
