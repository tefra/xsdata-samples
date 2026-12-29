from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtNumFmt3:
    class Meta:
        name = "CT_NumFmt"

    num_fmt_id: int = field(
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        }
    )
    format_code: str = field(
        metadata={
            "name": "formatCode",
            "type": "Attribute",
        }
    )
