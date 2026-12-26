from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.item_scheme_type import ItemSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class CodelistBaseType(ItemSchemeType):
    """
    CodelistType defines the structure of a codelist.

    A codelist is defined as a list from which some statistical concepts
    (coded concepts) take their values.
    """
