from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class MobilityFacilityEnumeration(StrEnum):
    """
    Values for Mobility Facility: TPEG pti_table 23.

    :cvar PTI23_255_4:
    :cvar UNKNOWN:
    :cvar PTI23_16:
    :cvar SUITABLE_FOR_WHEEL_CHAIRS:
    :cvar PTI23_16_1:
    :cvar LOW_FLOOR:
    :cvar PTI23_16_2:
    :cvar BOARDING_ASSISTANCE:
    :cvar PTI23_16_3:
    :cvar STEP_FREE_ACCESS:
    :cvar TACTILE_PLATFORM_EDGES:
    :cvar ONBOARD_ASSISTANCE:
    :cvar UNACCOMPANIED_MINOR_ASSISTANCE:
    :cvar AUDIO_INFORMATION:
    :cvar VISUAL_INFORMATION:
    :cvar DISPLAYS_FOR_VISUALLY_IMPAIRED:
    :cvar AUDIO_FOR_HEARING_IMPAIRED:
    :cvar TACTILE_PATFORM_EDGES: deprecated (SIRI 2.1) - use
        'tactilePlatformEdges' instead
    """

    PTI23_255_4 = "pti23_255_4"
    UNKNOWN = "unknown"
    PTI23_16 = "pti23_16"
    SUITABLE_FOR_WHEEL_CHAIRS = "suitableForWheelChairs"
    PTI23_16_1 = "pti23_16_1"
    LOW_FLOOR = "lowFloor"
    PTI23_16_2 = "pti23_16_2"
    BOARDING_ASSISTANCE = "boardingAssistance"
    PTI23_16_3 = "pti23_16_3"
    STEP_FREE_ACCESS = "stepFreeAccess"
    TACTILE_PLATFORM_EDGES = "tactilePlatformEdges"
    ONBOARD_ASSISTANCE = "onboardAssistance"
    UNACCOMPANIED_MINOR_ASSISTANCE = "unaccompaniedMinorAssistance"
    AUDIO_INFORMATION = "audioInformation"
    VISUAL_INFORMATION = "visualInformation"
    DISPLAYS_FOR_VISUALLY_IMPAIRED = "displaysForVisuallyImpaired"
    AUDIO_FOR_HEARING_IMPAIRED = "audioForHearingImpaired"
    TACTILE_PATFORM_EDGES = "tactilePatformEdges"
