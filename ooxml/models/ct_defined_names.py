from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_defined_name import CtDefinedName

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDefinedNames:
    class Meta:
        name = "CT_DefinedNames"

    defined_name: list[CtDefinedName] = field(
        default_factory=list,
        metadata={
            "name": "definedName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
