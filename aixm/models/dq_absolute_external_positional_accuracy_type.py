from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_dq_positional_accuracy_type import (
    AbstractDqPositionalAccuracyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqAbsoluteExternalPositionalAccuracyType(
    AbstractDqPositionalAccuracyType
):
    class Meta:
        name = "DQ_AbsoluteExternalPositionalAccuracy_Type"
