from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class ReferentTypeEnum1(StrEnum):
    BOUNDARY = "boundary"
    INTERSECTION = "intersection"
    REFERENCE_MARKER = "referenceMarker"
    LANDMARK = "landmark"
    ROAD_NODE = "roadNode"
    EXTENDED = "_extended"
