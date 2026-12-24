from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.diesel_type_enum_2 import DieselTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.refill_point_1 import RefillPoint1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class DieselRefillPoint1(RefillPoint1):
    class Meta:
        name = "DieselRefillPoint"

    diesel_type: list[DieselTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "dieselType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    cetane: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    diesel_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dieselRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
