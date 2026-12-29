from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_handout_master import CtHandoutMaster

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class HandoutMaster(CtHandoutMaster):
    class Meta:
        name = "handoutMaster"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
