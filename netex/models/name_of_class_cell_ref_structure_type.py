from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCellRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Cell.
    """

    CELL = "Cell"
    CELL_IN_CONTEXT = "CellInContext"
    CELLS = "cells"
