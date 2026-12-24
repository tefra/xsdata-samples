from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_absolute_external_positional_accuracy_type import (
    DqAbsoluteExternalPositionalAccuracyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqAbsoluteExternalPositionalAccuracy(
    DqAbsoluteExternalPositionalAccuracyType
):
    class Meta:
        name = "DQ_AbsoluteExternalPositionalAccuracy"
        namespace = "http://www.isotc211.org/2005/gmd"
