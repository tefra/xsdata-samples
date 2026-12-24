from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MobilityFacilityEnumeration(StrEnum):
    UNKNOWN = "unknown"
    LOW_FLOOR = "lowFloor"
    STEP_FREE_ACCESS = "stepFreeAccess"
    SUITABLE_FOR_PUSHCHAIRS = "suitableForPushchairs"
    SUITABLE_FOR_WHEELCHAIRS = "suitableForWheelchairs"
    SUITABLE_FOR_HEAVILIY_DISABLED = "suitableForHeaviliyDisabled"
    SUITABLE_FOR_HEAVILY_DISABLED = "suitableForHeavilyDisabled"
    BOARDING_ASSISTANCE = "boardingAssistance"
    ONBOARD_ASSISTANCE = "onboardAssistance"
    UNACCOMPANIED_MINOR_ASSISTANCE = "unaccompaniedMinorAssistance"
    TACTILE_PLATFORM_EDGES = "tactilePlatformEdges"
    TACTILE_GUIDING_STRIPS = "tactileGuidingStrips"
    RAISED_KERB = "raisedKerb"
