from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_part_gallery import CtDocPartGallery
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartCategory:
    class Meta:
        name = "CT_DocPartCategory"

    name: CtString2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    gallery: CtDocPartGallery = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
