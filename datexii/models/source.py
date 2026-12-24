from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.source_type_enum_2 import SourceTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Source:
    source_country: str | None = field(
        default=None,
        metadata={
            "name": "sourceCountry",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 2,
        },
    )
    source_identification: str | None = field(
        default=None,
        metadata={
            "name": "sourceIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    source_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "sourceName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    source_type: SourceTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "sourceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    reliable: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    source_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_sourceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
