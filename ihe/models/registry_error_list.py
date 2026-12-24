from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_error import RegistryError

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryErrorList:
    """
    The RegistryErrorList is derived from the ErrorList element from the
    ebXML Message Service Specification.
    """

    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"

    registry_error: list[RegistryError] = field(
        default_factory=list,
        metadata={
            "name": "RegistryError",
            "type": "Element",
            "min_occurs": 1,
        },
    )
    highest_severity: str | None = field(
        default=None,
        metadata={
            "name": "highestSeverity",
            "type": "Attribute",
        },
    )
