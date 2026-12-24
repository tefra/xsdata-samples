from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_ground_light_system_type import (
    AbstractGroundLightSystemType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractGroundLightSystem(AbstractGroundLightSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
