from __future__ import annotations

from dataclasses import dataclass

from aixm.models.fire_fighting_service_type import FireFightingServiceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FireFightingService(FireFightingServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
