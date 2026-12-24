from __future__ import annotations

from dataclasses import dataclass

from aixm.models.service_operational_status_type import (
    ServiceOperationalStatusType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ServiceOperationalStatus(ServiceOperationalStatusType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
