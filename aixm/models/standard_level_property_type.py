from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.standard_level import StandardLevel

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelPropertyType(AbstractAixmpropertyType):
    standard_level: StandardLevel | None = field(
        metadata={
            "name": "StandardLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
