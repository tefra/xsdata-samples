from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtEmpty2:
    class Meta:
        name = "CT_Empty"
