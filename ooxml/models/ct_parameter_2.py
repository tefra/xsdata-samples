from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_parameter_type import StParameterType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtParameter2:
    class Meta:
        name = "CT_Parameter"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sql_type: int = field(
        default=0,
        metadata={
            "name": "sqlType",
            "type": "Attribute",
        },
    )
    parameter_type: StParameterType = field(
        default=StParameterType.PROMPT,
        metadata={
            "name": "parameterType",
            "type": "Attribute",
        },
    )
    refresh_on_change: bool = field(
        default=False,
        metadata={
            "name": "refreshOnChange",
            "type": "Attribute",
        },
    )
    prompt: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    boolean: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    double: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    integer: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    string: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cell: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
