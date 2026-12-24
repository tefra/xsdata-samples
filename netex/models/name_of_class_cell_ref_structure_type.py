from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCellRefStructureType(StrEnum):
    CELL = "Cell"
    CELL_IN_CONTEXT = "CellInContext"
    CELLS = "cells"
