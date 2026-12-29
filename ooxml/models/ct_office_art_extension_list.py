from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension import CtOfficeArtExtension

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtOfficeArtExtensionList:
    class Meta:
        name = "CT_OfficeArtExtensionList"

    ext: list[CtOfficeArtExtension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
