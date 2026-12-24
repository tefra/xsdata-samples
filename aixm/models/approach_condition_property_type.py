from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.approach_condition import ApproachCondition

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachConditionPropertyType(AbstractAixmpropertyType):
    approach_condition: ApproachCondition | None = field(
        metadata={
            "name": "ApproachCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
