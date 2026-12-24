from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_pattern import OperatingPattern
from datexii.models.operating_restrictions_enum_2 import (
    OperatingRestrictionsEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OperatingRestriction(OperatingPattern):
    context: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    type_value: OperatingRestrictionsEnum2 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    operating_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
