from __future__ import annotations

from dataclasses import dataclass

from .ticket_validator_equipment_ref_structure import (
    TicketValidatorEquipmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketValidatorEquipmentRef(TicketValidatorEquipmentRefStructure):
    """
    Identifier of a TICKET VALIDATOR.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
