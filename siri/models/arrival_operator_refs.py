from __future__ import annotations

from dataclasses import dataclass

from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ArrivalOperatorRefs(OperatorRefStructure):
    """
    OPERATORs of of service up until arrival.

    May change for departure. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
