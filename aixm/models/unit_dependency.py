from __future__ import annotations

from dataclasses import dataclass

from aixm.models.unit_dependency_type import UnitDependencyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnitDependency(UnitDependencyType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
