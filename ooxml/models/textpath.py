from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_text_path import CtTextPath

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Textpath(CtTextPath):
    class Meta:
        name = "textpath"
        namespace = "urn:schemas-microsoft-com:vml"
