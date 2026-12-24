from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.callsign_detail import CallsignDetail

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CallsignDetailPropertyType(AbstractAixmpropertyType):
    callsign_detail: CallsignDetail | None = field(
        metadata={
            "name": "CallsignDetail",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
