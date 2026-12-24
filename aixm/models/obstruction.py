from __future__ import annotations

from dataclasses import dataclass

from aixm.models.obstruction_type import ObstructionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Obstruction(ObstructionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
