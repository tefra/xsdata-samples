from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_time_complex_type import AbstractTimeComplexType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractTimeComplex(AbstractTimeComplexType):
    """
    gml:AbstractTimeComplex is an aggregation of temporal primitives and
    acts as the head of a substitution group for temporal complexes.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
