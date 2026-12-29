from __future__ import annotations

from dataclasses import dataclass

from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CellRefDummy(VersionOfObjectRefStructure):
    """
    Dummy Reference to a FARE TABLE CELL.
    """

    class Meta:
        name = "CellRef_Dummy"
        namespace = "http://www.netex.org.uk/netex"
