from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .entitlement_constraint_structure import EntitlementConstraintStructure
from .sales_offer_package_ref import SalesOfferPackageRef
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageEntitlementRequiredVersionStructure(
    UsageParameterVersionStructure
):
    """
    Type for SALES OFFER PACKAGE ENTITLEMENT REQUIRED.

    Attributes:
        sales_offer_package_ref:
        minimum_qualification_period: Minimum duration that required
            product must be held to be eligible.
        entitlement_constraint: Limits on choices associated with
            entitlement +v1.1
    """

    class Meta:
        name = "SalesOfferPackageEntitlementRequired_VersionStructure"

    sales_offer_package_ref: SalesOfferPackageRef | None = field(
        default=None,
        metadata={
            "name": "SalesOfferPackageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_qualification_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumQualificationPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entitlement_constraint: EntitlementConstraintStructure | None = field(
        default=None,
        metadata={
            "name": "EntitlementConstraint",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
