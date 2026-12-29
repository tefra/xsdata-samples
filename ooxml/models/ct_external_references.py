from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_reference import CtExternalReference

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalReferences:
    class Meta:
        name = "CT_ExternalReferences"

    external_reference: list[CtExternalReference] = field(
        default_factory=list,
        metadata={
            "name": "externalReference",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
