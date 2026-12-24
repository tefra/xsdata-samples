from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.address_line_type_enum_2 import AddressLineTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class AddressLine:
    type_value: AddressLineTypeEnum2 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        }
    )
    text: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        }
    )
    address_line_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_addressLineExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
    order: int = field(
        metadata={
            "type": "Attribute",
        }
    )
