from __future__ import annotations

from dataclasses import dataclass

from aixm.models.prime_meridian_type import PrimeMeridianType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PrimeMeridian1(PrimeMeridianType):
    """
    A gml:PrimeMeridian defines the origin from which longitude values are
    determined.

    The default value for the prime meridian gml:identifier value is
    "Greenwich".
    """

    class Meta:
        name = "PrimeMeridian"
        namespace = "http://www.opengis.net/gml/3.2"
