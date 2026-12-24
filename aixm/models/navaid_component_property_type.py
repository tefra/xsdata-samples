from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.navaid_component import NavaidComponent

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidComponentPropertyType(AbstractAixmpropertyType):
    navaid_component: NavaidComponent | None = field(
        metadata={
            "name": "NavaidComponent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
