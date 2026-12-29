from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_doc_part_behavior import StDocPartBehavior

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartBehavior:
    class Meta:
        name = "CT_DocPartBehavior"

    val: StDocPartBehavior = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
