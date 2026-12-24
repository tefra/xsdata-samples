from __future__ import annotations

from dataclasses import dataclass

from aixm.models.seaplane_ramp_site_type import SeaplaneRampSiteType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneRampSite(SeaplaneRampSiteType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
