from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
)


class StCalendarType(StrEnum):
    GREGORIAN = "gregorian"
    GREGORIAN_US = "gregorianUs"
    GREGORIAN_ME_FRENCH = "gregorianMeFrench"
    GREGORIAN_ARABIC = "gregorianArabic"
    HIJRI = "hijri"
    HEBREW = "hebrew"
    TAIWAN = "taiwan"
    JAPAN = "japan"
    THAI = "thai"
    KOREA = "korea"
    SAKA = "saka"
    GREGORIAN_XLIT_ENGLISH = "gregorianXlitEnglish"
    GREGORIAN_XLIT_FRENCH = "gregorianXlitFrench"
    NONE = "none"
