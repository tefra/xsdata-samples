from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.runway_section_contamination import RunwaySectionContamination

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwaySectionContaminationPropertyType(AbstractAixmpropertyType):
    runway_section_contamination: RunwaySectionContamination | None = field(
        metadata={
            "name": "RunwaySectionContamination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
