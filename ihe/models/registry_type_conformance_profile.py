from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


class RegistryTypeConformanceProfile(StrEnum):
    REGISTRY_FULL = "registryFull"
    REGISTRY_LITE = "registryLite"
