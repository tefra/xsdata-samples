from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.final_profile import FinalProfile

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FinalProfilePropertyType(AbstractAixmpropertyType):
    final_profile: FinalProfile | None = field(
        metadata={
            "name": "FinalProfile",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
