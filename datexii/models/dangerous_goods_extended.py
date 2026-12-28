from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.hazardous_materials import HazardousMaterials

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class DangerousGoodsExtended(HazardousMaterials):
    adr_class_value: list[str] = field(
        default_factory=list,
        metadata={
            "name": "adrClassValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_occurs": 13,
            "max_length": 1024,
            "pattern": r"^(?:[1-9]|[4-6].[1-2]|4.3)$",
        },
    )
    dangerous_goods_extended_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dangerousGoodsExtendedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
