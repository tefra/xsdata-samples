from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_connection_site import CtConnectionSite

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtConnectionSiteList:
    class Meta:
        name = "CT_ConnectionSiteList"

    cxn: list[CtConnectionSite] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
