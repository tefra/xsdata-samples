from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class HeightTypeEnum1(StrEnum):
    ELLIPSOIDAL_HEIGHT = "ellipsoidalHeight"
    GRAVITY_RELATED_HEIGHT = "gravityRelatedHeight"
    RELATIVE_HEIGHT = "relativeHeight"
    EXTENDED = "_extended"
