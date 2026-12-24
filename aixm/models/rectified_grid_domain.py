from __future__ import annotations

from dataclasses import dataclass

from aixm.models.domain_set_type import DomainSetType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class RectifiedGridDomain(DomainSetType):
    class Meta:
        name = "rectifiedGridDomain"
        namespace = "http://www.opengis.net/gml/3.2"
