from __future__ import annotations

from dataclasses import dataclass

from aixm.models.postal_address_type import PostalAddressType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PostalAddress(PostalAddressType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
