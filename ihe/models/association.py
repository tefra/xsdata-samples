from __future__ import annotations

from dataclasses import dataclass

from ihe.models.association_type1 import AssociationType1

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class Association(AssociationType1):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
