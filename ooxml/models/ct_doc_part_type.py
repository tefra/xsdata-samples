from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_doc_part_type import StDocPartType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartType:
    class Meta:
        name = "CT_DocPartType"

    val: StDocPartType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
