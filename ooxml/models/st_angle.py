from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StAngle(StrEnum):
    ANY = "any"
    VALUE_30 = "30"
    VALUE_45 = "45"
    VALUE_60 = "60"
    VALUE_90 = "90"
    AUTO = "auto"
