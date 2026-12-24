from __future__ import annotations

from dataclasses import dataclass

from aixm.models.reference_type import ReferenceType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractReference(ReferenceType):
    """
    gml:abstractReference may be used as the head of a subtitution group of
    more specific elements providing a value by-reference.
    """

    class Meta:
        name = "abstractReference"
        namespace = "http://www.opengis.net/gml/3.2"
