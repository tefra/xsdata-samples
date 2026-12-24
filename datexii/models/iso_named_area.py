from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.named_area import NamedArea
from datexii.models.subdivision_type_enum_2 import SubdivisionTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class IsoNamedArea(NamedArea):
    subdivision_type: SubdivisionTypeEnum2 = field(
        metadata={
            "name": "subdivisionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    subdivision_code: str = field(
        metadata={
            "name": "subdivisionCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 3,
        }
    )
    iso_named_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_isoNamedAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
