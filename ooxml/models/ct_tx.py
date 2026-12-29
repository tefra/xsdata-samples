from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_str_ref import CtStrRef
from ooxml.models.ct_text_body import CtTextBody

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTx:
    class Meta:
        name = "CT_Tx"

    str_ref_or_rich: CtStrRef | CtTextBody = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "strRef",
                    "type": CtStrRef,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "rich",
                    "type": CtTextBody,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        }
    )
