from __future__ import annotations

from dataclasses import dataclass

from aixm.models.floating_dock_site_type import FloatingDockSiteType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FloatingDockSite(FloatingDockSiteType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
