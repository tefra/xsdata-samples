from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class HierarchyElementTypeEnum1(StrEnum):
    CAMPUS = "campus"
    PLACE = "place"
    SUBPLACE_ELEMENT = "subplaceElement"
    IDENTIFIED_AREA = "identifiedArea"
    SPACE = "space"
    EXTENDED = "_extended"
