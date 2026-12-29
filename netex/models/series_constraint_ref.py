from __future__ import annotations

from dataclasses import dataclass

from .series_constraint_ref_structure import SeriesConstraintRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeriesConstraintRef(SeriesConstraintRefStructure):
    """
    Reference to a SERIES CONSTRAINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
