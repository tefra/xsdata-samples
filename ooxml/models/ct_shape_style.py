from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtShapeStyle:
    class Meta:
        name = "CT_ShapeStyle"

    ln_ref: CtStyleMatrixReference = field(
        metadata={
            "name": "lnRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    fill_ref: CtStyleMatrixReference = field(
        metadata={
            "name": "fillRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    effect_ref: CtStyleMatrixReference = field(
        metadata={
            "name": "effectRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    font_ref: CtFontReference = field(
        metadata={
            "name": "fontRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
