from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.url_link_type_enum_2 import UrlLinkTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class UrlLink:
    url_link_address: str = field(
        metadata={
            "name": "urlLinkAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    url_link_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "urlLinkDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    url_link_type: UrlLinkTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "urlLinkType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    url_link_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_urlLinkExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
