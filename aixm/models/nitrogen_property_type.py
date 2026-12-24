from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.nitrogen import Nitrogen

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NitrogenPropertyType(AbstractAixmpropertyType):
    nitrogen: Nitrogen | None = field(
        metadata={
            "name": "Nitrogen",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
