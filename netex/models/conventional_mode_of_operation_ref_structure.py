from __future__ import annotations

from dataclasses import dataclass

from .mode_of_operation_ref_structure import ModeOfOperationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ConventionalModeOfOperationRefStructure(ModeOfOperationRefStructure):
    """
    Type for a reference to a CONVENTIONAL MODE OF OPERATION.
    """
