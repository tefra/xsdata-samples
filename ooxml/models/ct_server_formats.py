from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_server_format import CtServerFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtServerFormats:
    class Meta:
        name = "CT_ServerFormats"

    server_format: list[CtServerFormat] = field(
        default_factory=list,
        metadata={
            "name": "serverFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
