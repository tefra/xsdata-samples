from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.missed_approach_group import MissedApproachGroup

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachGroupPropertyType(AbstractAixmpropertyType):
    missed_approach_group: MissedApproachGroup | None = field(
        metadata={
            "name": "MissedApproachGroup",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
