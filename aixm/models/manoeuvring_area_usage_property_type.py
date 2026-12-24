from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.manoeuvring_area_usage import ManoeuvringAreaUsage

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ManoeuvringAreaUsagePropertyType(AbstractAixmpropertyType):
    manoeuvring_area_usage: ManoeuvringAreaUsage | None = field(
        metadata={
            "name": "ManoeuvringAreaUsage",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
