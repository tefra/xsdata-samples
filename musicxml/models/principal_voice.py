from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.principal_voice_halign import PrincipalVoiceHalign
from musicxml.models.principal_voice_symbol import PrincipalVoiceSymbol
from musicxml.models.principal_voice_type import PrincipalVoiceType
from musicxml.models.principal_voice_valign import PrincipalVoiceValign


@dataclass(kw_only=True)
class PrincipalVoice:
    class Meta:
        name = "principal-voice"

    type_value: PrincipalVoiceType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    valign: PrincipalVoiceValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: PrincipalVoiceHalign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    symbol: PrincipalVoiceSymbol = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field()
