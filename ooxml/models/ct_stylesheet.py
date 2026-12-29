from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_borders import CtBorders
from ooxml.models.ct_cell_style_xfs import CtCellStyleXfs
from ooxml.models.ct_cell_styles import CtCellStyles
from ooxml.models.ct_cell_xfs import CtCellXfs
from ooxml.models.ct_colors_2 import CtColors2
from ooxml.models.ct_dxfs import CtDxfs
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_fills import CtFills
from ooxml.models.ct_fonts_2 import CtFonts2
from ooxml.models.ct_num_fmts import CtNumFmts
from ooxml.models.ct_table_styles import CtTableStyles

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtStylesheet:
    class Meta:
        name = "CT_Stylesheet"

    num_fmts: CtNumFmts | None = field(
        default=None,
        metadata={
            "name": "numFmts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    fonts: CtFonts2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    fills: CtFills | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    borders: CtBorders | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    cell_style_xfs: CtCellStyleXfs | None = field(
        default=None,
        metadata={
            "name": "cellStyleXfs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    cell_xfs: CtCellXfs | None = field(
        default=None,
        metadata={
            "name": "cellXfs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    cell_styles: CtCellStyles | None = field(
        default=None,
        metadata={
            "name": "cellStyles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    dxfs: CtDxfs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    table_styles: CtTableStyles | None = field(
        default=None,
        metadata={
            "name": "tableStyles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    colors: CtColors2 | None = field(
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
