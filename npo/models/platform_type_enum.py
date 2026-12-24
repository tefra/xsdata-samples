from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class PlatformTypeEnum(StrEnum):
    INTERNETVOD = "INTERNETVOD"
    TVVOD = "TVVOD"
    TVVODHD = "TVVODHD"
    PLUSVOD = "PLUSVOD"
    NPOPLUSVOD = "NPOPLUSVOD"
    TEST = "TEST"


PlatformTypeEnum.INTERNETVOD.__doc__ = "NPO Start"
PlatformTypeEnum.TVVOD.__doc__ = "Distributeurs Nederland"
PlatformTypeEnum.TVVODHD.__doc__ = "Distributeurs België"
PlatformTypeEnum.PLUSVOD.__doc__ = "NPO Plus / NLZiet"
PlatformTypeEnum.NPOPLUSVOD.__doc__ = "Unused?"
