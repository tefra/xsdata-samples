from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ParkingVehicleEnumeration(StrEnum):
    """
    Allowed values for PARKING VEHICLE types.

    Attributes:
        CYCLE: +v1.2.2
        PEDAL_CYCLE:
        E_CYCLE: +v1.2.2
        MOPED:
        MOTORCYCLE:
        MOTORCYCLE_WITH_SIDECAR:
        MOTOR_SCOOTER:
        TWO_WHEELED_VEHICLE:
        THREE_WHEELED_VEHICLE:
        CAR:
        MICRO_CAR: +v1.2.2
        MINI_CAR: +v1.2.2
        SMALL_CAR:
        PASSENGER_CAR:
        LARGE_CAR:
        FOUR_WHEEL_DRIVE:
        TAXI:
        CAMPER_CAR:
        CAR_WITH_TRAILER:
        CAR_WITH_CARAVAN:
        MINIBUS:
        MINIVAN: +v1.2.2
        BUS:
        VAN:
        TRANSPORTER: +v1.2.2
        LARGE_VAN:
        HIGH_SIDED_VEHICLE:
        LIGHT_GOODS_VEHICLE:
        HEAVY_GOODS_VEHICLE:
        AGRICULTURAL_VEHICLE:
        TANKER:
        TRUCK:
        TRAM:
        ARTICULATED_VEHICLE:
        VEHICLE_WITH_TRAILER:
        LIGHT_GOODS_VEHICLE_WITH_TRAILER:
        HEAVY_GOODS_VEHICLE_WITH_TRAILER:
        SNOWMOBILE: +v1.2.2
        UNDEFINED:
        OTHER:
        ALL_PASSENGER_VEHICLES:
        ALL:
    """

    CYCLE = "cycle"
    PEDAL_CYCLE = "pedalCycle"
    E_CYCLE = "eCycle"
    MOPED = "moped"
    MOTORCYCLE = "motorcycle"
    MOTORCYCLE_WITH_SIDECAR = "motorcycleWithSidecar"
    MOTOR_SCOOTER = "motorScooter"
    TWO_WHEELED_VEHICLE = "twoWheeledVehicle"
    THREE_WHEELED_VEHICLE = "threeWheeledVehicle"
    CAR = "car"
    MICRO_CAR = "microCar"
    MINI_CAR = "miniCar"
    SMALL_CAR = "smallCar"
    PASSENGER_CAR = "passengerCar"
    LARGE_CAR = "largeCar"
    FOUR_WHEEL_DRIVE = "fourWheelDrive"
    TAXI = "taxi"
    CAMPER_CAR = "camperCar"
    CAR_WITH_TRAILER = "carWithTrailer"
    CAR_WITH_CARAVAN = "carWithCaravan"
    MINIBUS = "minibus"
    MINIVAN = "minivan"
    BUS = "bus"
    VAN = "van"
    TRANSPORTER = "transporter"
    LARGE_VAN = "largeVan"
    HIGH_SIDED_VEHICLE = "highSidedVehicle"
    LIGHT_GOODS_VEHICLE = "lightGoodsVehicle"
    HEAVY_GOODS_VEHICLE = "heavyGoodsVehicle"
    AGRICULTURAL_VEHICLE = "agriculturalVehicle"
    TANKER = "tanker"
    TRUCK = "truck"
    TRAM = "tram"
    ARTICULATED_VEHICLE = "articulatedVehicle"
    VEHICLE_WITH_TRAILER = "vehicleWithTrailer"
    LIGHT_GOODS_VEHICLE_WITH_TRAILER = "lightGoodsVehicleWithTrailer"
    HEAVY_GOODS_VEHICLE_WITH_TRAILER = "heavyGoodsVehicleWithTrailer"
    SNOWMOBILE = "snowmobile"
    UNDEFINED = "undefined"
    OTHER = "other"
    ALL_PASSENGER_VEHICLES = "allPassengerVehicles"
    ALL = "all"
