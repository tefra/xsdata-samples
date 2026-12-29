from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_part_behavior import CtDocPartBehavior

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartBehaviors:
    class Meta:
        name = "CT_DocPartBehaviors"

    behavior: list[CtDocPartBehavior] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
