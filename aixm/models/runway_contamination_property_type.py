from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.runway_contamination import RunwayContamination

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayContaminationPropertyType(AbstractAixmpropertyType):
    runway_contamination: RunwayContamination | None = field(
        metadata={
            "name": "RunwayContamination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
