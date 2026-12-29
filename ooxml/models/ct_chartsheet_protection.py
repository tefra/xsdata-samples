from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartsheetProtection:
    class Meta:
        name = "CT_ChartsheetProtection"

    password: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "algorithmName",
            "type": "Attribute",
        },
    )
    hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "hashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "saltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    spin_count: int | None = field(
        default=None,
        metadata={
            "name": "spinCount",
            "type": "Attribute",
        },
    )
    content: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    objects: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
