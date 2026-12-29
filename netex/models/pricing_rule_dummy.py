from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingRuleDummy(DataManagedObjectStructure):
    """
    Dummy abstract type of Pricing rule.
    """

    class Meta:
        name = "PricingRule_Dummy"
        namespace = "http://www.netex.org.uk/netex"
