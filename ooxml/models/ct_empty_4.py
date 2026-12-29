from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "urn:schemas-microsoft-com:office:powerpoint"


@dataclass(kw_only=True)
class CtEmpty4:
    class Meta:
        name = "CT_Empty"
