from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_dq_element_type import AbstractDqElementType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractDqThematicAccuracyType(AbstractDqElementType):
    class Meta:
        name = "AbstractDQ_ThematicAccuracy_Type"
