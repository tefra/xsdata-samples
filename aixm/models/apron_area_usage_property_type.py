from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.apron_area_usage import ApronAreaUsage

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronAreaUsagePropertyType(AbstractAixmpropertyType):
    apron_area_usage: ApronAreaUsage | None = field(
        metadata={
            "name": "ApronAreaUsage",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
