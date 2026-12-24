from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class InternationalIdentifier:
    country: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 2,
        }
    )
    national_identifier: str = field(
        metadata={
            "name": "nationalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        }
    )
    international_identifier_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_internationalIdentifierExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
