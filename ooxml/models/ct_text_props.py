from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_flat_text import CtFlatText
from ooxml.models.ct_shape3_d import CtShape3D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtTextProps:
    class Meta:
        name = "CT_TextProps"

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
