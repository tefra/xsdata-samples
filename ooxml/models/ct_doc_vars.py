from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_var import CtDocVar

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocVars:
    class Meta:
        name = "CT_DocVars"

    doc_var: list[CtDocVar] = field(
        default_factory=list,
        metadata={
            "name": "docVar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
