from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_path import CtPath

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Path(CtPath):
    class Meta:
        name = "path"
        namespace = "urn:schemas-microsoft-com:vml"
