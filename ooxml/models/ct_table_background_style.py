from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_effect_properties import CtEffectProperties
from ooxml.models.ct_fill_properties import CtFillProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableBackgroundStyle:
    class Meta:
        name = "CT_TableBackgroundStyle"

    fill_or_fill_ref: CtFillProperties | CtStyleMatrixReference | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "fill",
                    "type": CtFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "fillRef",
                    "type": CtStyleMatrixReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    effect_or_effect_ref: (
        CtEffectProperties | CtStyleMatrixReference | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "effect",
                    "type": CtEffectProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effectRef",
                    "type": CtStyleMatrixReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
