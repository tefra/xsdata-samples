from __future__ import annotations

from dataclasses import dataclass

from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OperationalUnitRefStructure(OperatorRefStructure):
    """
    Type for reference to an Operatorational Unit Code.
    """
