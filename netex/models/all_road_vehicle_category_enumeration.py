from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AllRoadVehicleCategoryEnumeration(StrEnum):
    """
    All road vehicle types.

    Attributes:
        SCOOTER:
        E_SCOOTER:
        CYCLE: All bicycles.
        PEDAL_CYCLE: Non-motorised (without any kind of pedalling aid)
            cycle.
        E_CYCLE: Electric cycle.
        CARGO_CYCLE: Cycle for cargo transportation. +v2.0
        TRICYCLE:
        TANDEM:
        MOPED:
        MOTORCYCLE:
        QUADBIKE:
        CAR:
        MICRO_CAR:
        MINI_CAR:
        SMALL_CAR:
        MEDIUM_CAR:
        LARGE_CAR:
        MINIVAN:
        TRANSPORTER:
        VAN:
        SNOWMOBILE:
        MOTORCYCLE_WITH_SIDECAR:
        MOTOR_SCOOTER:
        TWO_WHEELED_VEHICLE:
        THREE_WHEELED_VEHICLE:
        PASSENGER_CAR:
        FOUR_WHEEL_DRIVE:
        TAXI:
        CAMPER_CAR:
        CARAVAN:
        CAR_WITH_TRAILER:
        CAR_WITH_CARAVAN:
        MINIBUS:
        UNDEFINED:
        OTHER:
        ALL_PASSENGER_VEHICLES:
        ALL:
        BUS:
        LARGE_VAN:
        HIGH_SIDED_VEHICLE:
        LIGHT_GOODS_VEHICLE:
        HEAVY_GOODS_VEHICLE:
        AGRICULTURAL_VEHICLE:
        TANKER:
        TRUCK:
        ARTICULATED_VEHICLE:
        LARGE_TRAILER:
        VEHICLE_WITH_TRAILER:
        LIGHT_GOODS_VEHICLE_WITH_TRAILER:
        HEAVY_GOODS_VEHICLE_WITH_TRAILER:
    """

    SCOOTER = "scooter"
    E_SCOOTER = "eScooter"
    CYCLE = "cycle"
    PEDAL_CYCLE = "pedalCycle"
    E_CYCLE = "eCycle"
    CARGO_CYCLE = "cargoCycle"
    TRICYCLE = "tricycle"
    TANDEM = "tandem"
    MOPED = "moped"
    MOTORCYCLE = "motorcycle"
    QUADBIKE = "quadbike"
    CAR = "car"
    MICRO_CAR = "microCar"
    MINI_CAR = "miniCar"
    SMALL_CAR = "smallCar"
    MEDIUM_CAR = "mediumCar"
    LARGE_CAR = "largeCar"
    MINIVAN = "minivan"
    TRANSPORTER = "transporter"
    VAN = "van"
    SNOWMOBILE = "snowmobile"
    MOTORCYCLE_WITH_SIDECAR = "motorcycleWithSidecar"
    MOTOR_SCOOTER = "motorScooter"
    TWO_WHEELED_VEHICLE = "twoWheeledVehicle"
    THREE_WHEELED_VEHICLE = "threeWheeledVehicle"
    PASSENGER_CAR = "passengerCar"
    FOUR_WHEEL_DRIVE = "fourWheelDrive"
    TAXI = "taxi"
    CAMPER_CAR = "camperCar"
    CARAVAN = "caravan"
    CAR_WITH_TRAILER = "carWithTrailer"
    CAR_WITH_CARAVAN = "carWithCaravan"
    MINIBUS = "minibus"
    UNDEFINED = "undefined"
    OTHER = "other"
    ALL_PASSENGER_VEHICLES = "allPassengerVehicles"
    ALL = "all"
    BUS = "bus"
    LARGE_VAN = "largeVan"
    HIGH_SIDED_VEHICLE = "highSidedVehicle"
    LIGHT_GOODS_VEHICLE = "lightGoodsVehicle"
    HEAVY_GOODS_VEHICLE = "heavyGoodsVehicle"
    AGRICULTURAL_VEHICLE = "agriculturalVehicle"
    TANKER = "tanker"
    TRUCK = "truck"
    ARTICULATED_VEHICLE = "articulatedVehicle"
    LARGE_TRAILER = "largeTrailer"
    VEHICLE_WITH_TRAILER = "vehicleWithTrailer"
    LIGHT_GOODS_VEHICLE_WITH_TRAILER = "lightGoodsVehicleWithTrailer"
    HEAVY_GOODS_VEHICLE_WITH_TRAILER = "heavyGoodsVehicleWithTrailer"
