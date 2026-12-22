from __future__ import annotations

from dataclasses import dataclass

from siri.models.interchange_ref_structure import InterchangeRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InterchangeRef(InterchangeRefStructure):
    """
    Reference to a SERVICE JOURNEY INTERCHANGE.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
