from __future__ import annotations

from dataclasses import dataclass

from aixm.models.callsign_detail_type import CallsignDetailType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CallsignDetail(CallsignDetailType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
