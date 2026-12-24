from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.marking_element import MarkingElement

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkingElementPropertyType(AbstractAixmpropertyType):
    marking_element: MarkingElement | None = field(
        metadata={
            "name": "MarkingElement",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
