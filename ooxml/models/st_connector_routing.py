from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StConnectorRouting(StrEnum):
    STRA = "stra"
    BEND = "bend"
    CURVE = "curve"
    LONG_CURVE = "longCurve"
