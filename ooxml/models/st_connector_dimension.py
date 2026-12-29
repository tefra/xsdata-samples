from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StConnectorDimension(StrEnum):
    VALUE_1_D = "1D"
    VALUE_2_D = "2D"
    CUST = "cust"
