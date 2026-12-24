from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class EquipmentOrSystemTypeEnum1(StrEnum):
    ANPR_CAMERAS = "anprCameras"
    AUTOMATED_TOLL_SYSTEM = "automatedTollSystem"
    CCTV_CAMERAS = "cctvCameras"
    EMERGENCY_ROADSIDE_TELEPHONES = "emergencyRoadsideTelephones"
    FIRE_DETECTION_EQUIPMENT = "fireDetectionEquipment"
    GALLERY_LIGHTS = "galleryLights"
    LANE_CONTROL_SIGNS = "laneControlSigns"
    LEVEL_CROSSING = "levelCrossing"
    MATRIX_SIGNS = "matrixSigns"
    RAMP_CONTROLS = "rampControls"
    ROADSIDE_COMMUNICATIONS_SYSTEM = "roadsideCommunicationsSystem"
    ROADSIDE_POWER_SYSTEM = "roadsidePowerSystem"
    SPEED_CONTROL_SIGNS = "speedControlSigns"
    STREET_LIGHTING = "streetLighting"
    TEMPORARY_TRAFFIC_LIGHTS = "temporaryTrafficLights"
    TOLL_GATES = "tollGates"
    TRAFFIC_LIGHT_SETS = "trafficLightSets"
    TRAFFIC_SIGNALS = "trafficSignals"
    TUNNEL_EMERGENCY_PHONES = "tunnelEmergencyPhones"
    TUNNEL_FIRE_FIGHTING_EQUIPMENT = "tunnelFireFightingEquipment"
    TUNNEL_LIGHTS = "tunnelLights"
    TUNNEL_MOBILE_COMMUNICATION = "tunnelMobileCommunication"
    TUNNEL_RADIO_COMMUNICATION = "tunnelRadioCommunication"
    TUNNEL_SAFETY_SYSTEM = "tunnelSafetySystem"
    TUNNEL_VENTILATION = "tunnelVentilation"
    VARIABLE_MESSAGE_SIGNS = "variableMessageSigns"
    OTHER = "other"
    EXTENDED = "_extended"
