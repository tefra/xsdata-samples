from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_light_system_type import ApronLightSystemType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronLightSystem(ApronLightSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
