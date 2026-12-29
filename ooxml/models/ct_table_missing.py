from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableMissing:
    class Meta:
        name = "CT_TableMissing"
