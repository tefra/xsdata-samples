from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .general_group_of_entities_ref import GeneralGroupOfEntitiesRef
from .type_of_concession_ref import TypeOfConcessionRef
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommercialProfileVersionStructure(UsageParameterVersionStructure):
    """
    Type for COMMERCIAL PROFILE.

    Attributes:
        type_of_concession_ref:
        consumption_amount: Financial Factor.
        consumption_units: Consumption Factor.
        general_group_of_entities_ref:
    """

    class Meta:
        name = "CommercialProfile_VersionStructure"

    type_of_concession_ref: TypeOfConcessionRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfConcessionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    consumption_amount: Decimal | None = field(
        default=None,
        metadata={
            "name": "ConsumptionAmount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    consumption_units: Decimal | None = field(
        default=None,
        metadata={
            "name": "ConsumptionUnits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    general_group_of_entities_ref: GeneralGroupOfEntitiesRef | None = field(
        default=None,
        metadata={
            "name": "GeneralGroupOfEntitiesRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
