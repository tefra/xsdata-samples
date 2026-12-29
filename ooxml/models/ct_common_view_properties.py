from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_scale2_d import CtScale2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommonViewProperties:
    class Meta:
        name = "CT_CommonViewProperties"

    scale: CtScale2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    origin: CtPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    var_scale: bool = field(
        default=False,
        metadata={
            "name": "varScale",
            "type": "Attribute",
        },
    )
