from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeRadioSignalBaseTypeValue(StrEnum):
    AZIMUTH = "AZIMUTH"
    DISTANCE = "DISTANCE"
    BEAM = "BEAM"
    VOICE = "VOICE"
    DATALINK = "DATALINK"
