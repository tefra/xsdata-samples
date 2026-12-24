from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_area_usage_type import ApronAreaUsageType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronAreaUsage(ApronAreaUsageType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
