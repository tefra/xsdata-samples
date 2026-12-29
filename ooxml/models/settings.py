from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_settings import CtSettings

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Settings(CtSettings):
    class Meta:
        name = "settings"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
