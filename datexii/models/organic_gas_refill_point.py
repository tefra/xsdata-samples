from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organic_gas_type_enum_2 import OrganicGasTypeEnum2
from datexii.models.refill_point_1 import RefillPoint1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class OrganicGasRefillPoint(RefillPoint1):
    organic_gas_type: list[OrganicGasTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "organicGasType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    organic_gas_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organicGasRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
