from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class SupplementalPictogramEnum1(StrEnum):
    DISTANCE_TO_THE_BEGINNING_OF_THE_APPLICATION_ZONE = (
        "distanceToTheBeginningOfTheApplicationZone"
    )
    EXCEPT_ANY_POWER_DRIVEN_VEHICLE_DRAWING_TRAILER = (
        "exceptAnyPowerDrivenVehicleDrawingTrailer"
    )
    EXCEPT_BUS = "exceptBus"
    EXCEPT_GOODS_VEHICLES = "exceptGoodsVehicles"
    EXCEPT_SEMITRAILER = "exceptSemitrailer"
    EXCEPT_VEHICLES_CARRYING_DANGEROUS_GOODS = (
        "exceptVehiclesCarryingDangerousGoods"
    )
    IN_CASE_OF_ICE_OR_SNOW = "inCaseOfIceOrSnow"
    LENGTH_OF_THE_APPLICATION_ZONE = "lengthOfTheApplicationZone"
    RESTRICTED_TO_ANY_POWER_DRIVEN_VEHICLE_DRAWING_TRAILER = (
        "restrictedToAnyPowerDrivenVehicleDrawingTrailer"
    )
    RESTRICTED_TO_BUS = "restrictedToBus"
    RESTRICTED_TO_GOODS_VEHICLES = "restrictedToGoodsVehicles"
    RESTRICTED_TO_SEMI_TRAILER = "restrictedToSemiTrailer"
    RESTRICTED_TO_VEHICLES_CARRYING_DANGEROUS_GOODS = (
        "restrictedToVehiclesCarryingDangerousGoods"
    )
    MAINTENANCE_VEHICLES = "maintenanceVehicles"
    SNOW_PLOUGHS = "snowPloughs"
    OTHER = "other"
    EXTENDED = "_extended"
