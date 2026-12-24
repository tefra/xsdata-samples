from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.apron_contamination import ApronContamination

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronContaminationPropertyType(AbstractAixmpropertyType):
    apron_contamination: ApronContamination | None = field(
        metadata={
            "name": "ApronContamination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
