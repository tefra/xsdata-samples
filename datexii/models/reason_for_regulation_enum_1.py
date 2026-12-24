from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class ReasonForRegulationEnum1(StrEnum):
    OTHER = "other"
    PROTECTION_OF_NOISE_AND_EMISSIONS = "protectionOfNoiseAndEmissions"
    PROTECTION_OF_ROAD = "protectionOfRoad"
    PROTECTION_OF_WATERS = "protectionOfWaters"
    PUBLIC_SAFETY = "publicSafety"
    RESEARCH_AND_TEST = "researchAndTest"
    ROADWORKS = "roadworks"
    TRAFFIC_ORDER = "trafficOrder"
    TRAFFIC_SAFETY = "trafficSafety"
    EXTENDED = "_extended"
