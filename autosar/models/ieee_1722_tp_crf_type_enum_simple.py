from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class Ieee1722TpCrfTypeEnumSimple(StrEnum):
    """
    :cvar AUDIO_SAMPLE: CRF_AUDIO_SAMPLE, Audio sample timestamp
    :cvar MACHINE_CYCLE: CRF_MACHINE_CYCLE, Machine cycle timestamp
    :cvar USER: CRF_USER, User specified
    :cvar VIDEO_FRAME: CRF_VIDEO_FRAME, Video frame sync timestamp
    :cvar VIDEO_LINE: CRF_VIDEO_LINE, Video line sync timestamp
    """

    AUDIO_SAMPLE = "AUDIO-SAMPLE"
    MACHINE_CYCLE = "MACHINE-CYCLE"
    USER = "USER"
    VIDEO_FRAME = "VIDEO-FRAME"
    VIDEO_LINE = "VIDEO-LINE"
