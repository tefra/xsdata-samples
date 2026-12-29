from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .block_refs_rel_structure import BlockRefsRelStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .recharging_process_enumeration import RechargingProcessEnumeration
from .recharging_steps_rel_structure import RechargingStepsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPlanVersionStructure(DataManagedObjectStructure):
    """
    Type for RECHARGING PLAN.

    Attributes:
        name: Name of RECHARGING PLAN.
        description: Description of RECHARGING PLAN.
        recharging_process_type: Type of recharging process
        total_charge_energy: Overall quantity of energy for charging in
            Watt Hours [Wh].
        charging_duration: Overall duration of the charging process in
            seconds, without preparation time.
        recharging_steps: Parts of a RECHARGING PLAN.
        block_refs: Blocks using RECHARGING PLAN.
    """

    class Meta:
        name = "RechargingPlan_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    recharging_process_type: RechargingProcessEnumeration | None = field(
        default=None,
        metadata={
            "name": "RechargingProcessType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    total_charge_energy: Decimal | None = field(
        default=None,
        metadata={
            "name": "TotalChargeEnergy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    charging_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ChargingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    recharging_steps: RechargingStepsRelStructure | None = field(
        default=None,
        metadata={
            "name": "rechargingSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    block_refs: BlockRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "blockRefs",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
