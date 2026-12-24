from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dangerous_goods_regulations_enum_2 import (
    DangerousGoodsRegulationsEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class HazardousMaterials:
    chemical_name: MultilingualString = field(
        metadata={
            "name": "chemicalName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    dangerous_goods_flash_point: float | None = field(
        default=None,
        metadata={
            "name": "dangerousGoodsFlashPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    dangerous_goods_regulations: DangerousGoodsRegulationsEnum2 | None = field(
        default=None,
        metadata={
            "name": "dangerousGoodsRegulations",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    hazard_code_identification: str | None = field(
        default=None,
        metadata={
            "name": "hazardCodeIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    hazard_code_version_number: int | None = field(
        default=None,
        metadata={
            "name": "hazardCodeVersionNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    hazard_substance_item_page_number: str | None = field(
        default=None,
        metadata={
            "name": "hazardSubstanceItemPageNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    trem_card_number: str | None = field(
        default=None,
        metadata={
            "name": "tremCardNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    undg_number: str | None = field(
        default=None,
        metadata={
            "name": "undgNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    volume_of_dangerous_goods: float | None = field(
        default=None,
        metadata={
            "name": "volumeOfDangerousGoods",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    weight_of_dangerous_goods: float | None = field(
        default=None,
        metadata={
            "name": "weightOfDangerousGoods",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    hazardous_materials_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_hazardousMaterialsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
