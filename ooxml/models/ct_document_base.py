from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_1 import CtBackground1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocumentBase:
    class Meta:
        name = "CT_DocumentBase"

    background: CtBackground1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
