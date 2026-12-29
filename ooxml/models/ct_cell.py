from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_formula import CtCellFormula
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_rst import CtRst
from ooxml.models.st_cell_type import StCellType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCell:
    class Meta:
        name = "CT_Cell"

    f: CtCellFormula | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    v: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    is_value: CtRst | None = field(
        default=None,
        metadata={
            "name": "is",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    s: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    t: StCellType = field(
        default=StCellType.N,
        metadata={
            "type": "Attribute",
        },
    )
    cm: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    vm: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    ph: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
