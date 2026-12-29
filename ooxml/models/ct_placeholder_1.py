from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPlaceholder1:
    class Meta:
        name = "CT_Placeholder"

    doc_part: CtString2 = field(
        metadata={
            "name": "docPart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
