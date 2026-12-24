from __future__ import annotations

from dataclasses import dataclass

from ihe.models.specification_link_type import SpecificationLinkType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class SpecificationLink(SpecificationLinkType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
