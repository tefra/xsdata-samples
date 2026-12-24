from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_blast_pad_type import RunwayBlastPadType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayBlastPad(RunwayBlastPadType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
