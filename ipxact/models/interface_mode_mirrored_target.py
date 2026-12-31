from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.mode_ref import ModeRef
from ipxact.models.unsigned_longint_expression import UnsignedLongintExpression
from ipxact.models.unsigned_positive_longint_expression import (
    UnsignedPositiveLongintExpression,
)

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class InterfaceModeMirroredTarget:
    """
    :ivar base_addresses: Represents a set of remap base addresses.
    """

    class Meta:
        global_type = False

    base_addresses: InterfaceModeMirroredTarget.BaseAddresses | None = field(
        default=None,
        metadata={
            "name": "baseAddresses",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )

    @dataclass(kw_only=True)
    class BaseAddresses:
        """
        :ivar remap_addresses:
        :ivar range: The address range of mirrored target, expressed as
            the number of bitsInLAU from the containing busInterface.
        """

        remap_addresses: list[
            InterfaceModeMirroredTarget.BaseAddresses.RemapAddresses
        ] = field(
            default_factory=list,
            metadata={
                "name": "remapAddresses",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                "min_occurs": 1,
            },
        )
        range: UnsignedPositiveLongintExpression = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            }
        )

        @dataclass(kw_only=True)
        class RemapAddresses:
            """
            :ivar remap_address: Base of an address block, expressed as
                the number of bitsInLAU from the containing
                busInterface. The modeRef element indicates the name of
                the mode for which this address is valid.
            :ivar mode_ref:
            :ivar id:
            """

            remap_address: UnsignedLongintExpression = field(
                metadata={
                    "name": "remapAddress",
                    "type": "Element",
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                }
            )
            mode_ref: list[ModeRef] = field(
                default_factory=list,
                metadata={
                    "name": "modeRef",
                    "type": "Element",
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
            )
            id: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                    "namespace": "http://www.w3.org/XML/1998/namespace",
                    "id": True,
                },
            )
