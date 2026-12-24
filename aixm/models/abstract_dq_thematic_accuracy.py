from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_dq_thematic_accuracy_type import (
    AbstractDqThematicAccuracyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractDqThematicAccuracy(AbstractDqThematicAccuracyType):
    class Meta:
        name = "AbstractDQ_ThematicAccuracy"
        namespace = "http://www.isotc211.org/2005/gmd"
