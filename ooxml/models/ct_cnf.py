from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCnf:
    class Meta:
        name = "CT_Cnf"

    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 12,
            "pattern": r"^(?:[01]*)$",
        },
    )
    first_row: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "firstRow",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    last_row: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "lastRow",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    first_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "firstColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    last_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "lastColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    odd_vband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "oddVBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    even_vband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "evenVBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    odd_hband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "oddHBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    even_hband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "evenHBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    first_row_first_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "firstRowFirstColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    first_row_last_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "firstRowLastColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    last_row_first_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "lastRowFirstColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    last_row_last_column: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "lastRowLastColumn",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
