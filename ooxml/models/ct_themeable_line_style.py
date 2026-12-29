from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtThemeableLineStyle:
    class Meta:
        name = "CT_ThemeableLineStyle"

    ln_or_ln_ref: CtLineProperties | CtStyleMatrixReference = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ln",
                    "type": CtLineProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lnRef",
                    "type": CtStyleMatrixReference,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
