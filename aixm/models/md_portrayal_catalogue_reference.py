from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_portrayal_catalogue_reference_type import (
    MdPortrayalCatalogueReferenceType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdPortrayalCatalogueReference(MdPortrayalCatalogueReferenceType):
    class Meta:
        name = "MD_PortrayalCatalogueReference"
        namespace = "http://www.isotc211.org/2005/gmd"
