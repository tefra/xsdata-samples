from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_3 import CtExtension3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExtensionList3:
    class Meta:
        name = "CT_ExtensionList"

    ext: list[CtExtension3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
