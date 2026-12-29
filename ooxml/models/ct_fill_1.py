from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gradient_fill import CtGradientFill
from ooxml.models.ct_pattern_fill import CtPatternFill

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFill1:
    class Meta:
        name = "CT_Fill"

    pattern_fill_or_gradient_fill: CtPatternFill | CtGradientFill | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "patternFill",
                        "type": CtPatternFill,
                        "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                    },
                    {
                        "name": "gradientFill",
                        "type": CtGradientFill,
                        "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                    },
                ),
            },
        )
    )
