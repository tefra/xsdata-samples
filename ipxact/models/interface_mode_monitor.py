from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.group import Group
from ipxact.models.interface_mode_monitor_interface_mode import (
    InterfaceModeMonitorInterfaceMode,
)

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class InterfaceModeMonitor:
    """
    :ivar group: Indicates which system interface is being monitored.
        Name must match a group name present on one or more ports in the
        corresonding bus definition.
    :ivar interface_mode:
    """

    class Meta:
        global_type = False

    group: Group | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    interface_mode: InterfaceModeMonitorInterfaceMode = field(
        metadata={
            "name": "interfaceMode",
            "type": "Attribute",
        }
    )
