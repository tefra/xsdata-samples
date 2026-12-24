from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.light_element_status import LightElementStatus

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LightElementStatusPropertyType(AbstractAixmpropertyType):
    light_element_status: LightElementStatus | None = field(
        metadata={
            "name": "LightElementStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
