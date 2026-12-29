from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import (
    CtBlipFillProperties,
    CtEffectContainer,
)
from ooxml.models.ct_custom_geometry2_d import CtCustomGeometry2D
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_group_fill_properties import CtGroupFillProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_shape3_d import CtShape3D
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.st_black_white_mode import StBlackWhiteMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtShapeProperties:
    class Meta:
        name = "CT_ShapeProperties"

    xfrm: CtTransform2D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    cust_geom_or_prst_geom: CtCustomGeometry2D | CtPresetGeometry2D | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "custGeom",
                        "type": CtCustomGeometry2D,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                    {
                        "name": "prstGeom",
                        "type": CtPresetGeometry2D,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                ),
            },
        )
    )
    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtBlipFillProperties
        | CtPatternFillProperties
        | CtGroupFillProperties
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noFill",
                    "type": CtNoFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "solidFill",
                    "type": CtSolidColorFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gradFill",
                    "type": CtGradientFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blipFill",
                    "type": CtBlipFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpFill",
                    "type": CtGroupFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    ln: CtLineProperties | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    effect_lst_or_effect_dag: CtEffectList | CtEffectContainer | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "effectLst",
                    "type": CtEffectList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effectDag",
                    "type": CtEffectContainer,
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
    sp3d: CtShape3D | None = field(
        default=None,
        metadata={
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
    bw_mode: StBlackWhiteMode | None = field(
        default=None,
        metadata={
            "name": "bwMode",
            "type": "Attribute",
        },
    )
