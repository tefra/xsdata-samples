from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_defined_name import CtExternalDefinedName

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalDefinedNames:
    class Meta:
        name = "CT_ExternalDefinedNames"

    defined_name: list[CtExternalDefinedName] = field(
        default_factory=list,
        metadata={
            "name": "definedName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
