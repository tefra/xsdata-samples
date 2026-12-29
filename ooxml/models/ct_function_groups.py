from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_function_group import CtFunctionGroup

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFunctionGroups:
    class Meta:
        name = "CT_FunctionGroups"

    function_group: list[CtFunctionGroup] = field(
        default_factory=list,
        metadata={
            "name": "functionGroup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    built_in_group_count: int = field(
        default=16,
        metadata={
            "name": "builtInGroupCount",
            "type": "Attribute",
        },
    )
