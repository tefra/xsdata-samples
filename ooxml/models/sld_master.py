from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_slide_master import CtSlideMaster

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class SldMaster(CtSlideMaster):
    class Meta:
        name = "sldMaster"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
