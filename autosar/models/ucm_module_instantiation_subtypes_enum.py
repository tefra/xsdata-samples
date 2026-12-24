from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class UcmModuleInstantiationSubtypesEnum(StrEnum):
    UCM_MASTER_MODULE_INSTANTIATION = "UCM-MASTER-MODULE-INSTANTIATION"
    UCM_MODULE_INSTANTIATION = "UCM-MODULE-INSTANTIATION"
    UCM_SUBORDINATE_MODULE_INSTANTIATION = (
        "UCM-SUBORDINATE-MODULE-INSTANTIATION"
    )
