from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class AspectRatioEnum(StrEnum):
    VALUE_4_3 = "4:3"
    VALUE_16_9 = "16:9"
    X_CIF = "xCIF"
    VALUE_9_16 = "9:16"
