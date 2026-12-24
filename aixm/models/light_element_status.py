from __future__ import annotations

from dataclasses import dataclass

from aixm.models.light_element_status_type import LightElementStatusType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LightElementStatus(LightElementStatusType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
