from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sector_design_type import SectorDesignType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SectorDesign(SectorDesignType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
