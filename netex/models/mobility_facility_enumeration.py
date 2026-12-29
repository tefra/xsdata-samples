from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MobilityFacilityEnumeration(StrEnum):
    """
    Allowed values for Mobility Facility: TPEG pti_table 23.

    Attributes:
        UNKNOWN: pti255_4
        LOW_FLOOR: pti23_16_1
        STEP_FREE_ACCESS: pti23_16_3
        SUITABLE_FOR_PUSHCHAIRS:
        SUITABLE_FOR_WHEELCHAIRS: pti23_16_1
        SUITABLE_FOR_HEAVILIY_DISABLED: DEPRECATED - Use
            suitableForHeavilyDisabled instead -v2.0
        SUITABLE_FOR_HEAVILY_DISABLED:
        BOARDING_ASSISTANCE: pti23_16_2
        ONBOARD_ASSISTANCE:
        UNACCOMPANIED_MINOR_ASSISTANCE:
        TACTILE_PLATFORM_EDGES:
        TACTILE_GUIDING_STRIPS:
        RAISED_KERB:
    """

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
