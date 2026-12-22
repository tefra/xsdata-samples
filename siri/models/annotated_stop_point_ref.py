from __future__ import annotations

from dataclasses import dataclass

from siri.models.annotated_stop_point_structure import (
    AnnotatedStopPointStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedStopPointRef(AnnotatedStopPointStructure):
    """
    SCHEDULED STOP POINT definition.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
