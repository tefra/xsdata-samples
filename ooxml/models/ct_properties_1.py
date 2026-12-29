from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_property import CtProperty

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
)


@dataclass(kw_only=True)
class CtProperties1:
    class Meta:
        name = "CT_Properties"

    property: list[CtProperty] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties",
        },
    )
