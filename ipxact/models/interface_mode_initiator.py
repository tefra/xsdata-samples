from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.addr_space_ref_type import AddrSpaceRefType
from ipxact.models.signed_longint_expression import SignedLongintExpression

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class InterfaceModeInitiator:
    """
    :ivar address_space_ref: If this initiator connects to an
        addressable bus, this element references the address space it
        maps to.
    """

    class Meta:
        global_type = False

    address_space_ref: InterfaceModeInitiator.AddressSpaceRef | None = field(
        default=None,
        metadata={
            "name": "addressSpaceRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )

    @dataclass(kw_only=True)
    class AddressSpaceRef(AddrSpaceRefType):
        """
        :ivar base_address: Base of an address space.
        :ivar mode_ref:
        """

        base_address: SignedLongintExpression | None = field(
            default=None,
            metadata={
                "name": "baseAddress",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        mode_ref: list[InterfaceModeInitiator.AddressSpaceRef.ModeRef] = field(
            default_factory=list,
            metadata={
                "name": "modeRef",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )

        @dataclass(kw_only=True)
        class ModeRef:
            """
            A reference to a mode.
            """

            value: str = field()
            id: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                    "namespace": "http://www.w3.org/XML/1998/namespace",
                    "id": True,
                },
            )
