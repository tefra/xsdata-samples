from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ApmcElementCreationEnumSimple(StrEnum):
    """
    :cvar CREATED_BY_INTEGRATOR: This literal indicates that the model
        element is explicitly created by an integrator during the
        deployment phase of the AUTOSAR workflow.
    :cvar DERIVED_FROM_DESIGN: This literal indicates that the model
        element is derived from information available in the design step
        of the AUTOSAR workflow.
    """

    CREATED_BY_INTEGRATOR = "CREATED-BY-INTEGRATOR"
    DERIVED_FROM_DESIGN = "DERIVED-FROM-DESIGN"
