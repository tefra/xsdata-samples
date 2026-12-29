from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblLook:
    class Meta:
        name = "CT_TblLook"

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
    no_hband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "noHBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_vband: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "noVBand",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    val: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 2,
            "format": "base16",
        },
    )
