from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_doc_part_gallery import StDocPartGallery

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartGallery:
    class Meta:
        name = "CT_DocPartGallery"

    val: StDocPartGallery = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
