from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_flat_text import CtFlatText
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_preset_text_shape import CtPresetTextShape
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_shape3_d import CtShape3D
from ooxml.models.ct_text_no_autofit import CtTextNoAutofit
from ooxml.models.ct_text_normal_autofit import CtTextNormalAutofit
from ooxml.models.ct_text_shape_autofit import CtTextShapeAutofit
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_horz_overflow_type import StTextHorzOverflowType
from ooxml.models.st_text_vert_overflow_type import StTextVertOverflowType
from ooxml.models.st_text_vertical_type import StTextVerticalType
from ooxml.models.st_text_wrapping_type import StTextWrappingType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBodyProperties:
    class Meta:
        name = "CT_TextBodyProperties"

    prst_tx_warp: CtPresetTextShape | None = field(
        default=None,
        metadata={
            "name": "prstTxWarp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    no_autofit_or_norm_autofit_or_sp_auto_fit: (
        CtTextNoAutofit | CtTextNormalAutofit | CtTextShapeAutofit | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noAutofit",
                    "type": CtTextNoAutofit,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "normAutofit",
                    "type": CtTextNormalAutofit,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "spAutoFit",
                    "type": CtTextShapeAutofit,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    scene3d: CtScene3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    sp3d_or_flat_tx: CtShape3D | CtFlatText | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sp3d",
                    "type": CtShape3D,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "flatTx",
                    "type": CtFlatText,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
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
    rot: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    spc_first_last_para: bool | None = field(
        default=None,
        metadata={
            "name": "spcFirstLastPara",
            "type": "Attribute",
        },
    )
    vert_overflow: StTextVertOverflowType | None = field(
        default=None,
        metadata={
            "name": "vertOverflow",
            "type": "Attribute",
        },
    )
    horz_overflow: StTextHorzOverflowType | None = field(
        default=None,
        metadata={
            "name": "horzOverflow",
            "type": "Attribute",
        },
    )
    vert: StTextVerticalType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    wrap: StTextWrappingType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    l_ins: int | str | None = field(
        default=None,
        metadata={
            "name": "lIns",
            "type": "Attribute",
        },
    )
    t_ins: int | str | None = field(
        default=None,
        metadata={
            "name": "tIns",
            "type": "Attribute",
        },
    )
    r_ins: int | str | None = field(
        default=None,
        metadata={
            "name": "rIns",
            "type": "Attribute",
        },
    )
    b_ins: int | str | None = field(
        default=None,
        metadata={
            "name": "bIns",
            "type": "Attribute",
        },
    )
    num_col: int | None = field(
        default=None,
        metadata={
            "name": "numCol",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 16,
        },
    )
    spc_col: int | None = field(
        default=None,
        metadata={
            "name": "spcCol",
            "type": "Attribute",
            "min_inclusive": 0,
        },
    )
    rtl_col: bool | None = field(
        default=None,
        metadata={
            "name": "rtlCol",
            "type": "Attribute",
        },
    )
    from_word_art: bool | None = field(
        default=None,
        metadata={
            "name": "fromWordArt",
            "type": "Attribute",
        },
    )
    anchor: StTextAnchoringType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    anchor_ctr: bool | None = field(
        default=None,
        metadata={
            "name": "anchorCtr",
            "type": "Attribute",
        },
    )
    force_aa: bool | None = field(
        default=None,
        metadata={
            "name": "forceAA",
            "type": "Attribute",
        },
    )
    upright: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    compat_ln_spc: bool | None = field(
        default=None,
        metadata={
            "name": "compatLnSpc",
            "type": "Attribute",
        },
    )
