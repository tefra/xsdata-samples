from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.touch_down_lift_off_contamination import (
    TouchDownLiftOffContamination,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffContaminationPropertyType(AbstractAixmpropertyType):
    touch_down_lift_off_contamination: TouchDownLiftOffContamination | None = (
        field(
            metadata={
                "name": "TouchDownLiftOffContamination",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
