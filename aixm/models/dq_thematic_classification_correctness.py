from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_thematic_classification_correctness_type import (
    DqThematicClassificationCorrectnessType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqThematicClassificationCorrectness(
    DqThematicClassificationCorrectnessType
):
    class Meta:
        name = "DQ_ThematicClassificationCorrectness"
        namespace = "http://www.isotc211.org/2005/gmd"
