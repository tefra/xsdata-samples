from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_2 import CtExtension2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtExtensionList2:
    class Meta:
        name = "CT_ExtensionList"

    ext: list[CtExtension2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
