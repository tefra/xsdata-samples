from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class InfrastructureDescriptorEnumExtensionType(StrEnum):
    IN_BICYCLE_UNDERPASS = "inBicycleUnderpass"
    IN_NON_VEHICULAR_UNDERPASS = "inNonVehicularUnderpass"
    IN_PEDESTRIAN_UNDERPASS = "inPedestrianUnderpass"
    ON_BICYCLE_BRIDGE = "onBicycleBridge"
    ON_BICYCLE_CROSSING = "onBicycleCrossing"
    ON_FOOT_BRIDGE = "onFootBridge"
    ON_GUIDED_BUS_WAY_CROSSING = "onGuidedBusWayCrossing"
    ON_HORSE_CROSSING = "onHorseCrossing"
    ON_LIGHT_RAIL_CROSSING = "onLightRailCrossing"
    ON_NON_VEHICULAR_BRIDGE = "onNonVehicularBridge"
    ON_MIXED_USE_CROSSING = "onMixedUseCrossing"
    ON_PEDESTRIAN_CROSSING = "onPedestrianCrossing"
    ON_TRAM_CROSSING = "onTramCrossing"
