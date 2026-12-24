from __future__ import annotations

from dataclasses import dataclass

from aixm.models.reference_type import ReferenceType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class QuantityTypeReference(ReferenceType):
    """
    The gml:quantityTypeReference property indicates the phenomenon to
    which the units apply.

    The content is a reference to a remote value.
    """

    class Meta:
        name = "quantityTypeReference"
        namespace = "http://www.opengis.net/gml/3.2"
