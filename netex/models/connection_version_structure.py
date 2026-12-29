from __future__ import annotations

from dataclasses import dataclass, field

from .connection_end_structure import ConnectionEndStructure
from .external_object_ref_structure import ExternalObjectRefStructure
from .transfer_version_structure import TransferVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ConnectionVersionStructure(TransferVersionStructure):
    """
    Type for a CONNECTION link restricts id.

    Attributes:
        external_connection_link_ref: An alternative code that uniquely
            identifies the CONNECTION link Specifically for use in AVMS
            systems that require an alias, if. For VDV compatibility.
            DEPRECATED - use privateCodes. -v2.0
        from_value: Origin end of CONNECTION.
        to: Destination end of CONNECTION.
        transfer_only: Whether connecting at this stop passengers may
            only transfer. If true, then they may not enter or exit at
            the station.
    """

    class Meta:
        name = "Connection_VersionStructure"

    external_connection_link_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_value: ConnectionEndStructure | None = field(
        default=None,
        metadata={
            "name": "From",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to: ConnectionEndStructure | None = field(
        default=None,
        metadata={
            "name": "To",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transfer_only: bool | None = field(
        default=None,
        metadata={
            "name": "TransferOnly",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
