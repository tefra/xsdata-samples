from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.address_line import AddressLine
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class Address:
    postcode: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
            "max_length": 1024,
        },
    )
    city: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
    country_code: str | None = field(
        default=None,
        metadata={
            "name": "countryCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
            "max_length": 2,
        },
    )
    address_line: list[AddressLine] = field(
        default_factory=list,
        metadata={
            "name": "addressLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
    address_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_addressExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
