from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxiway_light_system_type import TaxiwayLightSystemType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayLightSystem(TaxiwayLightSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
