from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_array import Vector

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
)


@dataclass(kw_only=True)
class CtVectorVariant:
    class Meta:
        name = "CT_VectorVariant"

    vector: Vector = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
        }
    )
