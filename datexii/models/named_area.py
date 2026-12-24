from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.multilingual_string import MultilingualString
from datexii.models.named_area_abstract import NamedAreaabstract
from datexii.models.named_area_extension_type import NamedAreaExtensionType
from datexii.models.named_area_type_enum_2 import NamedAreaTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NamedArea(NamedAreaabstract):
    area_name: MultilingualString = field(
        metadata={
            "name": "areaName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    named_area_type: NamedAreaTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "namedAreaType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    country: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 2,
        },
    )
    named_area_extension: NamedAreaExtensionType | None = field(
        default=None,
        metadata={
            "name": "_namedAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
