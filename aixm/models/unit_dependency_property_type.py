from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.unit_dependency import UnitDependency

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnitDependencyPropertyType(AbstractAixmpropertyType):
    unit_dependency: UnitDependency | None = field(
        metadata={
            "name": "UnitDependency",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
