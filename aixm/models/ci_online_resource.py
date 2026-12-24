from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ci_online_resource_type import CiOnlineResourceType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class CiOnlineResource(CiOnlineResourceType):
    class Meta:
        name = "CI_OnlineResource"
        namespace = "http://www.isotc211.org/2005/gmd"
