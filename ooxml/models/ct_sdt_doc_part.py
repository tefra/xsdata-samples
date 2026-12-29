from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtDocPart:
    class Meta:
        name = "CT_SdtDocPart"

    doc_part_gallery: CtString2 | None = field(
        default=None,
        metadata={
            "name": "docPartGallery",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_part_category: CtString2 | None = field(
        default=None,
        metadata={
            "name": "docPartCategory",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_part_unique: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "docPartUnique",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
