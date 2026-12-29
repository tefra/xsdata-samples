from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_wrap import CtWrap

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class Wrap(CtWrap):
    class Meta:
        name = "wrap"
        namespace = "urn:schemas-microsoft-com:office:word"
