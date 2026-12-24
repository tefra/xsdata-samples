from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_service_type import AbstractServiceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractService(AbstractServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
