from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_clip_path import CtClipPath

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Clippath(CtClipPath):
    class Meta:
        name = "clippath"
        namespace = "urn:schemas-microsoft-com:office:office"
