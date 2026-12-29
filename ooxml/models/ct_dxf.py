from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_border_2 import CtBorder2
from ooxml.models.ct_cell_alignment import CtCellAlignment
from ooxml.models.ct_cell_protection import CtCellProtection
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_fill_1 import CtFill1
from ooxml.models.ct_font_2 import CtFont2
from ooxml.models.ct_num_fmt_3 import CtNumFmt3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDxf:
    class Meta:
        name = "CT_Dxf"

    font: CtFont2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    num_fmt: CtNumFmt3 | None = field(
        default=None,
        metadata={
            "name": "numFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    fill: CtFill1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    alignment: CtCellAlignment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    border: CtBorder2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    protection: CtCellProtection | None = field(
        default=None,
        metadata={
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
