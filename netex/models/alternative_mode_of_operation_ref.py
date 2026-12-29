from __future__ import annotations

from dataclasses import dataclass

from .alternative_mode_of_operation_ref_structure import (
    AlternativeModeOfOperationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeModeOfOperationRef(AlternativeModeOfOperationRefStructure):
    """
    Reference to a ALTERNATIVE MODE OF OPERATION. +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
