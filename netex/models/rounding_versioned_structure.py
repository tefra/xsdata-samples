from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .rounding_method_enumeration import RoundingMethodEnumeration
from .rounding_steps_rel_structure import RoundingStepsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundingVersionedStructure(DataManagedObjectStructure):
    """
    Type for ROUNDING.

    Attributes:
        name: Name of ROUNDING parameter set.
        rounding_method: Rounding method to use. If "down", "up" or
            "split". use modulus. If "step table" use ROUNDING STEPs.
        rounding_modulus: Rounding modulus to use if method is "down",
            "up" or "split".
        rounding_steps: PRICE amount. in specified currency.
    """

    class Meta:
        name = "Rounding_VersionedStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rounding_method: RoundingMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "RoundingMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rounding_modulus: Decimal | None = field(
        default=None,
        metadata={
            "name": "RoundingModulus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rounding_steps: RoundingStepsRelStructure | None = field(
        default=None,
        metadata={
            "name": "roundingSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
