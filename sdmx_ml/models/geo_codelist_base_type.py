from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.codelist_type import CodelistType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class GeoCodelistBaseType(CodelistType):
    """
    GeoCodelistBaseType is an abstract base refinement of a codelist that
    restricts the cods to be derived from the abstract GeoRefCode.
    """
