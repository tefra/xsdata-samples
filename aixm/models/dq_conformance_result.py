from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_conformance_result_type import DqConformanceResultType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqConformanceResult(DqConformanceResultType):
    class Meta:
        name = "DQ_ConformanceResult"
        namespace = "http://www.isotc211.org/2005/gmd"
