from __future__ import annotations

from dataclasses import dataclass, field

from .conventional_mode_of_operation_value_structure import (
    ConventionalModeOfOperationValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ConventionalModeOfOperation(ConventionalModeOfOperationValueStructure):
    """
    Legacy mode of operation which is provided as a scheduled and/or
    flexible publicly advertised transport offer. +v1.2.2.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
