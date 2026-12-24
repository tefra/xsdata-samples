from __future__ import annotations

from dataclasses import dataclass

from aixm.models.intermediate_leg_type import IntermediateLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class IntermediateLeg(IntermediateLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
