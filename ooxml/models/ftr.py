from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_hdr_ftr import CtHdrFtr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Ftr(CtHdrFtr):
    class Meta:
        name = "ftr"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
