from __future__ import annotations

from dataclasses import dataclass

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_designator_t import (
    StdDesignatorT,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class StdFamilyDesignator(StdDesignatorT):
    """
    Provides for defining a DOI for a broad grouping of standards.
    """

    class Meta:
        name = "std_family_designator"
        namespace = "http://www.crossref.org/schema/5.5.0"
