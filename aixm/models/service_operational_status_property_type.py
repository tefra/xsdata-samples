from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.service_operational_status import ServiceOperationalStatus

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ServiceOperationalStatusPropertyType(AbstractAixmpropertyType):
    service_operational_status: ServiceOperationalStatus | None = field(
        metadata={
            "name": "ServiceOperationalStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
