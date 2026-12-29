from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_slide_sync_properties import CtSlideSyncProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class SldSyncPr(CtSlideSyncProperties):
    class Meta:
        name = "sldSyncPr"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )
