from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_hdr_ftr import CtHdrFtr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Hdr(CtHdrFtr):
    class Meta:
        name = "hdr"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
