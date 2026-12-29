from __future__ import annotations

from dataclasses import dataclass, field

from .service_access_code_version_structure import (
    ServiceAccessCodeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceAccessCode(ServiceAccessCodeVersionStructure):
    """
    Code to access a service, can be numerical code, barcode, flashcode,
    etc. +v1.2.2.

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
