from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ApmcContainerDefSubtypesEnum(StrEnum):
    APMC_CHOICE_CONTAINER_DEF = "APMC-CHOICE-CONTAINER-DEF"
    APMC_CONTAINER_DEF = "APMC-CONTAINER-DEF"
    APMC_PARAM_CONF_CONTAINER_DEF = "APMC-PARAM-CONF-CONTAINER-DEF"
