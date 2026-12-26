from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.multiple_rest_use_symbols import MultipleRestUseSymbols


@dataclass(kw_only=True)
class MultipleRest:
    class Meta:
        name = "multiple-rest"

    use_symbols: MultipleRestUseSymbols | None = field(
        default=None,
        metadata={
            "name": "use-symbols",
            "type": "Attribute",
        },
    )
    value: str = field()
