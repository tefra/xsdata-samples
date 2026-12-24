from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aerial_refuelling_track_type import AerialRefuellingTrackType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingTrack(AerialRefuellingTrackType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
