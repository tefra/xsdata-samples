from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.diesel_vehicle_type_enum_2 import DieselVehicleTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.refill_point_2 import RefillPoint2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class DieselRefillPoint2(RefillPoint2):
    class Meta:
        name = "DieselRefillPoint"

    diesel_vehicle_type: DieselVehicleTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "dieselVehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    cetane: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    bio_diesel_share: float | None = field(
        default=None,
        metadata={
            "name": "bioDieselShare",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    diesel_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dieselRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
