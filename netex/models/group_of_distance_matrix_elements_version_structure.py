from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .distance_matrix_element_prices_rel_structure import (
    DistanceMatrixElementPricesRelStructure,
)
from .distance_matrix_elements_rel_structure import (
    DistanceMatrixElementsRelStructure,
)
from .geographical_structure_factors_rel_structure import (
    GeographicalStructureFactorsRelStructure,
)
from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .priceable_object_version_structure import (
    FareTablesRelStructure,
    PriceGroupsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfDistanceMatrixElementsVersionStructure(
    GroupOfEntitiesVersionStructure
):
    """
    Type for GROUP OF DISTANCE MATRIX ELEMENTs.

    Attributes:
        use_to_exclude: Whether contents of Group should be used to
            exclude (true) from a large list . The default is include
            (i.e.false)
        price_groups: PRICE GROUPs making up FARE PRODUCT.
        fare_tables: Other FARE TABLEs for DISTANCE MATRIX ELEMENT.
        distance: GROUP OF DISTANCE MATRIX ELEMENTs to use when
            advertising Train -If different from Id.
        structure_factors: Use of GEOGRAPHICAL STRUCTURE FACTORs in a
            particular sequence.
        notice_assignments: NOTICEs applying to element.
        members: TARIFFs applying to element.
        prices: prices associated with DISTANCE MATRIX ELEMENT.
    """

    class Meta:
        name = "GroupOfDistanceMatrixElements_VersionStructure"

    use_to_exclude: bool | None = field(
        default=None,
        metadata={
            "name": "UseToExclude",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    price_groups: PriceGroupsRelStructure | None = field(
        default=None,
        metadata={
            "name": "priceGroups",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_tables: FareTablesRelStructure | None = field(
        default=None,
        metadata={
            "name": "fareTables",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "Distance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    structure_factors: GeographicalStructureFactorsRelStructure | None = field(
        default=None,
        metadata={
            "name": "structureFactors",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    members: DistanceMatrixElementsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: DistanceMatrixElementPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
