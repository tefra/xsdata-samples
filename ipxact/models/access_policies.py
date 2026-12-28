from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.access_type import AccessType
from ipxact.models.mode_ref import ModeRef
from ipxact.models.vendor_extensions import VendorExtensions

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class AccessPolicies:
    class Meta:
        name = "accessPolicies"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    access_policy: list[AccessPolicies.AccessPolicy] = field(
        default_factory=list,
        metadata={
            "name": "accessPolicy",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class AccessPolicy:
        mode_ref: list[ModeRef] = field(
            default_factory=list,
            metadata={
                "name": "modeRef",
                "type": "Element",
            },
        )
        access: AccessType | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        vendor_extensions: VendorExtensions | None = field(
            default=None,
            metadata={
                "name": "vendorExtensions",
                "type": "Element",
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
