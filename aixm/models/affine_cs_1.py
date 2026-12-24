from __future__ import annotations

from dataclasses import dataclass

from aixm.models.affine_cstype import AffineCstype

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AffineCs1(AffineCstype):
    """
    gml:AffineCS is a two- or three-dimensional coordinate system with
    straight axes that are not necessarily orthogonal.

    An AffineCS shall have two or three gml:axis property elements; the
    number of property elements shall equal the dimension of the CS.
    """

    class Meta:
        name = "AffineCS"
        namespace = "http://www.opengis.net/gml/3.2"
