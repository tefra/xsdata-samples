from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_defaults import CtDocDefaults
from ooxml.models.ct_latent_styles import CtLatentStyles
from ooxml.models.ct_style_3 import CtStyle3

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtStyles:
    class Meta:
        name = "CT_Styles"

    doc_defaults: CtDocDefaults | None = field(
        default=None,
        metadata={
            "name": "docDefaults",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    latent_styles: CtLatentStyles | None = field(
        default=None,
        metadata={
            "name": "latentStyles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style: list[CtStyle3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
