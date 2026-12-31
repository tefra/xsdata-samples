from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.component_port_direction_type import (
    ComponentPortDirectionType,
)

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class StructTypeGroupStruct:
    """
    :ivar direction: The direction of a wire style port. The basic
        directions for a port are 'in' for input ports, 'out' for output
        port and 'inout' for bidirectional and tristate ports. A value
        of 'phantom' is also allowed and define a port that exist on the
        IP-XACT component but not on the HDL model.
    """

    class Meta:
        global_type = False

    direction: ComponentPortDirectionType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
