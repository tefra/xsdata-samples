from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_comment_1 import CtComment1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtComments1:
    class Meta:
        name = "CT_Comments"

    comment: list[CtComment1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
