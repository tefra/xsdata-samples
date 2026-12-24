from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractPropertiesWithScheduleType(AbstractAixmobjectType):
    pass
