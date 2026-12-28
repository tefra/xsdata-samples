from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.dynamics_enclosure import DynamicsEnclosure
from musicxml.models.dynamics_halign import DynamicsHalign
from musicxml.models.dynamics_line_through import DynamicsLineThrough
from musicxml.models.dynamics_overline import DynamicsOverline
from musicxml.models.dynamics_placement import DynamicsPlacement
from musicxml.models.dynamics_underline import DynamicsUnderline
from musicxml.models.dynamics_valign import DynamicsValign
from musicxml.models.f import F
from musicxml.models.ff import Ff
from musicxml.models.fff import Fff
from musicxml.models.ffff import Ffff
from musicxml.models.fffff import Fffff
from musicxml.models.ffffff import Ffffff
from musicxml.models.fp import Fp
from musicxml.models.fz import Fz
from musicxml.models.mf import Mf
from musicxml.models.mp import Mp
from musicxml.models.n import N
from musicxml.models.other_dynamics import OtherDynamics
from musicxml.models.p import P
from musicxml.models.pf import Pf
from musicxml.models.pp import Pp
from musicxml.models.ppp import Ppp
from musicxml.models.pppp import Pppp
from musicxml.models.ppppp import Ppppp
from musicxml.models.pppppp import Pppppp
from musicxml.models.rf import Rf
from musicxml.models.rfz import Rfz
from musicxml.models.sf import Sf
from musicxml.models.sffz import Sffz
from musicxml.models.sfp import Sfp
from musicxml.models.sfpp import Sfpp
from musicxml.models.sfz import Sfz
from musicxml.models.sfzp import Sfzp


@dataclass(kw_only=True)
class Dynamics:
    class Meta:
        name = "dynamics"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    enclosure: DynamicsEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    line_through: DynamicsLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: DynamicsOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: DynamicsUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: DynamicsPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: DynamicsValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: DynamicsHalign | None = field(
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
    choice: list[
        P
        | Pp
        | Ppp
        | Pppp
        | Ppppp
        | Pppppp
        | F
        | Ff
        | Fff
        | Ffff
        | Fffff
        | Ffffff
        | Mp
        | Mf
        | Sf
        | Sfp
        | Sfpp
        | Fp
        | Rf
        | Rfz
        | Sfz
        | Sffz
        | Fz
        | N
        | Pf
        | Sfzp
        | OtherDynamics
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "p",
                    "type": P,
                },
                {
                    "name": "pp",
                    "type": Pp,
                },
                {
                    "name": "ppp",
                    "type": Ppp,
                },
                {
                    "name": "pppp",
                    "type": Pppp,
                },
                {
                    "name": "ppppp",
                    "type": Ppppp,
                },
                {
                    "name": "pppppp",
                    "type": Pppppp,
                },
                {
                    "name": "f",
                    "type": F,
                },
                {
                    "name": "ff",
                    "type": Ff,
                },
                {
                    "name": "fff",
                    "type": Fff,
                },
                {
                    "name": "ffff",
                    "type": Ffff,
                },
                {
                    "name": "fffff",
                    "type": Fffff,
                },
                {
                    "name": "ffffff",
                    "type": Ffffff,
                },
                {
                    "name": "mp",
                    "type": Mp,
                },
                {
                    "name": "mf",
                    "type": Mf,
                },
                {
                    "name": "sf",
                    "type": Sf,
                },
                {
                    "name": "sfp",
                    "type": Sfp,
                },
                {
                    "name": "sfpp",
                    "type": Sfpp,
                },
                {
                    "name": "fp",
                    "type": Fp,
                },
                {
                    "name": "rf",
                    "type": Rf,
                },
                {
                    "name": "rfz",
                    "type": Rfz,
                },
                {
                    "name": "sfz",
                    "type": Sfz,
                },
                {
                    "name": "sffz",
                    "type": Sffz,
                },
                {
                    "name": "fz",
                    "type": Fz,
                },
                {
                    "name": "n",
                    "type": N,
                },
                {
                    "name": "pf",
                    "type": Pf,
                },
                {
                    "name": "sfzp",
                    "type": Sfzp,
                },
                {
                    "name": "other-dynamics",
                    "type": OtherDynamics,
                },
            ),
        },
    )
