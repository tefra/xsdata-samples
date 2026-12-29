from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StCxnType(StrEnum):
    PAR_OF = "parOf"
    PRES_OF = "presOf"
    PRES_PAR_OF = "presParOf"
    UNKNOWN_RELATIONSHIP = "unknownRelationship"
