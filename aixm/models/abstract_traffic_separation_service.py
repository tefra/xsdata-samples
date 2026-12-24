from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_traffic_separation_service_type import (
    AbstractTrafficSeparationServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractTrafficSeparationService(AbstractTrafficSeparationServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
