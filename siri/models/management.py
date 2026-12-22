from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.filter_exit_management import FilterExitManagement
from siri.models.life_cycle_management import LifeCycleManagement

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class Management:
    life_cycle_management: LifeCycleManagement | None = field(
        default=None,
        metadata={
            "name": "lifeCycleManagement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    filter_exit_management: FilterExitManagement | None = field(
        default=None,
        metadata={
            "name": "filterExitManagement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "managementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
