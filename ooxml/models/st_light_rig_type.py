from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StLightRigType(StrEnum):
    LEGACY_FLAT1 = "legacyFlat1"
    LEGACY_FLAT2 = "legacyFlat2"
    LEGACY_FLAT3 = "legacyFlat3"
    LEGACY_FLAT4 = "legacyFlat4"
    LEGACY_NORMAL1 = "legacyNormal1"
    LEGACY_NORMAL2 = "legacyNormal2"
    LEGACY_NORMAL3 = "legacyNormal3"
    LEGACY_NORMAL4 = "legacyNormal4"
    LEGACY_HARSH1 = "legacyHarsh1"
    LEGACY_HARSH2 = "legacyHarsh2"
    LEGACY_HARSH3 = "legacyHarsh3"
    LEGACY_HARSH4 = "legacyHarsh4"
    THREE_PT = "threePt"
    BALANCED = "balanced"
    SOFT = "soft"
    HARSH = "harsh"
    FLOOD = "flood"
    CONTRASTING = "contrasting"
    MORNING = "morning"
    SUNRISE = "sunrise"
    SUNSET = "sunset"
    CHILLY = "chilly"
    FREEZING = "freezing"
    FLAT = "flat"
    TWO_PT = "twoPt"
    GLOW = "glow"
    BRIGHT_ROOM = "brightRoom"
