from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_data_quality_type import DqDataQualityType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqDataQuality(DqDataQualityType):
    class Meta:
        name = "DQ_DataQuality"
        namespace = "http://www.isotc211.org/2005/gmd"
