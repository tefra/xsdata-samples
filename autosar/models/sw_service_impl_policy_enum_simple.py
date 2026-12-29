from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SwServiceImplPolicyEnumSimple(StrEnum):
    """
    :cvar INLINE: inline service definition.
    :cvar INLINE_CONDITIONAL: The service (in AUTOSAR: BswModuleEntry)
        is implemented in a way that it either resolves to an inline
        function or to a standard function depending on conditions set
        at a later point in time.

        The following two values are standardized (to be used for code
        sections only and exclusively to each other):

        * INLINE - The code section is declared with the keyword
          "inline".
        * LOCAL_INLINE - The code section is declared with the keyword
          "static inline".

        In both cases (INLINE and LOCAL_INLINE) the inline expansion
        depends on the compiler. Depending on this, the code section
        either corresponds to an actual section in memory or is put into
        the section of the caller.
    :cvar MACRO: macro service definition.
    :cvar STANDARD: Standard service and default value, if nothing is
        defined.
    """

    INLINE = "INLINE"
    INLINE_CONDITIONAL = "INLINE-CONDITIONAL"
    MACRO = "MACRO"
    STANDARD = "STANDARD"
