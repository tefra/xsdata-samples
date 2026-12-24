from __future__ import annotations

from dataclasses import dataclass

from aixm.models.li_lineage_type import LiLineageType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class LiLineage(LiLineageType):
    class Meta:
        name = "LI_Lineage"
        namespace = "http://www.isotc211.org/2005/gmd"
