from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ControlActionReasonCategory(StrEnum):
    ACCIDENT = "accident"
    ASSAULT = "assault"
    VANDALISM = "vandalism"
    NO_DRIVER = "noDriver"
    STRIKE = "strike"
    VEHICLE_SHORTAGE = "vehicleShortage"
    TECHNICAL_FAILURE = "technicalFailure"
    VEHICLE_BREAKDOWN = "vehicleBreakdown"
    INFRASTRUCTUR_FAILURE = "infrastructurFailure"
    DELAYS = "delays"
    REDUCEDSPEED = "reducedspeed"
    WEATHER = "weather"
    CONGESTION = "congestion"
    ROADWORK = "roadwork"
    CHANGED_ROUTE = "changedRoute"
    TRAFIC_INCIDENT = "traficIncident"
    EARLYDEPARTURE = "earlydeparture"
    WRONG_ROUTE = "wrongRoute"
    POLICE_DECISION = "policeDecision"
    SAFETY = "safety"
    SMOKE = "smoke"
    MEDICAL = "medical"
    HEAVYLOAD = "heavyload"
    RESTORE_OPERATION = "restoreOperation"
    MAINTENANCE = "maintenance"
    SERVICE_INFO = "serviceInfo"
    MARKETING_INFO = "marketingInfo"
    OTHER = "other"
