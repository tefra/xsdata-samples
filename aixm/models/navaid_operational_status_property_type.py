from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.navaid_operational_status import NavaidOperationalStatus

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidOperationalStatusPropertyType(AbstractAixmpropertyType):
    navaid_operational_status: NavaidOperationalStatus | None = field(
        metadata={
            "name": "NavaidOperationalStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
