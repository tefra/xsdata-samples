from __future__ import annotations

from dataclasses import dataclass

from aixm.models.final_profile_type import FinalProfileType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FinalProfile(FinalProfileType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
