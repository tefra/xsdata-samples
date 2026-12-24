from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.interpretation_value import InterpretationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Interpretation:
    """
    Property indicating how the timeslice is to be interpreted.

    See the AIXM Temporality model for details.
    """

    class Meta:
        name = "interpretation"
        namespace = "http://www.aixm.aero/schema/5.1.1"

    value: InterpretationValue = field()
