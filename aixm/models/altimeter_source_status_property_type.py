from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.altimeter_source_status import AltimeterSourceStatus

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AltimeterSourceStatusPropertyType(AbstractAixmpropertyType):
    altimeter_source_status: AltimeterSourceStatus | None = field(
        metadata={
            "name": "AltimeterSourceStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
