from __future__ import annotations

from dataclasses import dataclass

from aixm.models.reflector_type import ReflectorType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Reflector(ReflectorType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
