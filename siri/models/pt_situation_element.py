from __future__ import annotations

from dataclasses import dataclass

from siri.models.pt_situation_element_structure import (
    PtSituationElementStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PtSituationElement(PtSituationElementStructure):
    """
    Type for individual PT Incident.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
