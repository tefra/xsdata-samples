from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class VehicleTypeEnumExtensionType(StrEnum):
    ELECTRIC_BIKE = "electricBike"
    ELECTRIC_SCOOTER = "electricScooter"
    PERSONAL_LIGHT_ELECTRIC_VEHICLE = "personalLightElectricVehicle"
    AGRICULTURAL_AND_FORESTRY_VEHICLE = "agriculturalAndForestryVehicle"
    ANIMAL_DRAWN_VEHICLES = "animalDrawnVehicles"
    COACH = "coach"
    ELECTRIC_VEHICLES = "electricVehicles"
    EXTENDED_CAB_DUAL_PURPOSE_PICKUP = "extendedCabDualPurposePickup"
    FIRE_ENGINE = "fireEngine"
    FORESTRY_VEHICLE = "forestryVehicle"
    FOUR_STROKE_ENGINE_VEHICLE = "fourStrokeEngineVehicle"
    FOUR_WHEELED_VEHICLE = "fourWheeledVehicle"
    GOODS_VEHICLES = "goodsVehicles"
    GRITTER = "gritter"
    HANDCARTS = "handcarts"
    LOWSPEED_DISABLED_VEHICLE = "lowspeedDisabledVehicle"
    LOW_SPEED_MOTORISED_VEHICLE = "lowSpeedMotorisedVehicle"
    MICROCAR = "microcar"
    MOBILE_MACHINES = "mobileMachines"
    MOTORISED_HORSE_BOX = "motorisedHorseBox"
    MOTORISED_PERSONAL_TRANSPORT_DEVICES = "motorisedPersonalTransportDevices"
    MOTORIZED_VEHICLES = "motorizedVehicles"
    MOTORIZED_VEHICLES_WITHOUT_NUMBER_PLATE = (
        "motorizedVehiclesWithoutNumberPlate"
    )
    MOTOR_QUADRICYCLES = "motorQuadricycles"
    NON_MOTORIZED_VEHICLES = "nonMotorizedVehicles"
    PASSENGER_CAR_WITH_TRAILER = "passengerCarWithTrailer"
    PICKUP = "pickup"
    QUADRICYCLE = "quadricycle"
    SNOW_PLOUGH = "snowPlough"
    SOLO_MOTORCYCLE = "soloMotorcycle"
    TIPPER = "tipper"
    TRACTOR = "tractor"
    TWO_STROKE_ENGINE_VEHICLE = "twoStrokeEngineVehicle"
    WITH_EVEN_FIRST_NUMBER_REGISTRATION_PLATE = (
        "withEvenFirstNumberRegistrationPlate"
    )
    WITH_ODD_FIRST_NUMBER_REGISTRATION_PLATE = (
        "withOddFirstNumberRegistrationPlate"
    )
