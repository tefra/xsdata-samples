from __future__ import annotations

from dataclasses import dataclass

from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DepartureOperatorRefs(OperatorRefStructure):
    """
    OPERATORs of service for departure and onwards.

    May change from that for arrival. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
