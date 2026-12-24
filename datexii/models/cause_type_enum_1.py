from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class CauseTypeEnum1(StrEnum):
    ABNORMAL_TRAFFIC = "abnormalTraffic"
    ACCIDENT = "accident"
    ANIMAL_PRESENCE = "animalPresence"
    AUTHORITY_OPERATION = "authorityOperation"
    CONSTRUCTION_WORK = "constructionWork"
    DISTURBANCE = "disturbance"
    DRIVING_CONDITIONS = "drivingConditions"
    ENVIRONMENTAL_OBSTRUCTION = "environmentalObstruction"
    EQUIPMENT_OR_SYSTEM_FAULT = "equipmentOrSystemFault"
    INFRASTRUCTURE_DAMAGE_OBSTRUCTION = "infrastructureDamageObstruction"
    INSTRUCTION_TO_ROAD_USERS = "instructionToRoadUsers"
    NETWORK_MANAGEMENT = "networkManagement"
    NON_WEATHER_RELATED_ROAD_CONDITIONS = "nonWeatherRelatedRoadConditions"
    OBSTRUCTION = "obstruction"
    POOR_ENVIRONMENT = "poorEnvironment"
    PUBLIC_EVENT = "publicEvent"
    REROUTING = "rerouting"
    ROAD_MAINTENANCE = "roadMaintenance"
    ROAD_OPERATOR_SERVICE_DISRUPTION = "roadOperatorServiceDisruption"
    ROAD_OR_CARRIAGEWAY_OR_LANE_MANAGEMENT = (
        "roadOrCarriagewayOrLaneManagement"
    )
    ROADSIDE_ASSISTANCE = "roadsideAssistance"
    ROADSIDE_SERVICE_DISRUPTION = "roadsideServiceDisruption"
    SPEED_MANAGEMENT = "speedManagement"
    TRANSIT_SERVICE_DISRUPTION = "transitServiceDisruption"
    VEHICLE_OBSTRUCTION = "vehicleObstruction"
    WEATHER_RELATED_ROAD_CONDITIONS = "weatherRelatedRoadConditions"
    WINTER_EQUIPMENT_MANAGEMENT = "winterEquipmentManagement"
    EARLIER_EVENT = "earlierEvent"
    EARLIER_INCIDENT = "earlierIncident"
    HOLIDAY_TRAFFIC = "holidayTraffic"
    PROBLEMS_AT_BORDER_POST = "problemsAtBorderPost"
    PROBLEMS_AT_CUSTOM_POST = "problemsAtCustomPost"
    PROBLEMS_ON_LOCAL_ROADS = "problemsOnLocalRoads"
    ROADSIDE_EVENT = "roadsideEvent"
    RUBBER_NECKING = "rubberNecking"
    TECHNICAL_PROBLEMS = "technicalProblems"
    VANDALISM = "vandalism"
    OTHER = "other"
    EXTENDED = "_extended"
