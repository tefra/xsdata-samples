from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.circling_restriction import CirclingRestriction

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingRestrictionPropertyType(AbstractAixmpropertyType):
    circling_restriction: CirclingRestriction | None = field(
        metadata={
            "name": "CirclingRestriction",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
