from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_styles import CtStyles

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Styles(CtStyles):
    class Meta:
        name = "styles"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
