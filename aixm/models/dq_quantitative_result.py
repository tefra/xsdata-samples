from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_quantitative_result_type import DqQuantitativeResultType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqQuantitativeResult(DqQuantitativeResultType):
    class Meta:
        name = "DQ_QuantitativeResult"
        namespace = "http://www.isotc211.org/2005/gmd"
