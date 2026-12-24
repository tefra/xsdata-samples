from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.catalog_symbol import CatalogSymbol
from aixm.models.definition_type import DefinitionType
from aixm.models.quantity_type import QuantityType
from aixm.models.quantity_type_reference import QuantityTypeReference

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UnitDefinitionType(DefinitionType):
    quantity_type: QuantityType | None = field(
        default=None,
        metadata={
            "name": "quantityType",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    quantity_type_reference: QuantityTypeReference | None = field(
        default=None,
        metadata={
            "name": "quantityTypeReference",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    catalog_symbol: CatalogSymbol | None = field(
        default=None,
        metadata={
            "name": "catalogSymbol",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
