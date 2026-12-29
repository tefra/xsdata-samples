from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_1 import CtExtension1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtExtensionList1:
    class Meta:
        name = "CT_ExtensionList"

    ext: list[CtExtension1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
