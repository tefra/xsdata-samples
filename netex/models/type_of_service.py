from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_service_structure import TypeOfServiceStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfService(TypeOfServiceStructure):
    """
    Classification of a Service.

    Attributes:
        id: Reference to a TYPE OF SERVICE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
