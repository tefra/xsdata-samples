from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_table_background_style import CtTableBackgroundStyle
from ooxml.models.ct_table_part_style import CtTablePartStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableStyle1:
    class Meta:
        name = "CT_TableStyle"

    tbl_bg: CtTableBackgroundStyle | None = field(
        default=None,
        metadata={
            "name": "tblBg",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    whole_tbl: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "wholeTbl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    band1_h: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "band1H",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    band2_h: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "band2H",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    band1_v: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "band1V",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    band2_v: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "band2V",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    last_col: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "lastCol",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    first_col: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "firstCol",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    last_row: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "lastRow",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    se_cell: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "seCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    sw_cell: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "swCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    first_row: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "firstRow",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ne_cell: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "neCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    nw_cell: CtTablePartStyle | None = field(
        default=None,
        metadata={
            "name": "nwCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    style_id: str = field(
        metadata={
            "name": "styleId",
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    style_name: str = field(
        metadata={
            "name": "styleName",
            "type": "Attribute",
        }
    )
