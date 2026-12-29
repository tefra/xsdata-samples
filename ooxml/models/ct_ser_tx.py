from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_str_ref import CtStrRef

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSerTx:
    class Meta:
        name = "CT_SerTx"

    str_ref_or_v: CtStrRef | str = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "strRef",
                    "type": CtStrRef,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "v",
                    "type": str,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        }
    )
