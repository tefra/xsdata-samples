from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accent import Accent
from musicxml.models.breath_mark import BreathMark
from musicxml.models.caesura import Caesura
from musicxml.models.detached_legato import DetachedLegato
from musicxml.models.doit import Doit
from musicxml.models.falloff import Falloff
from musicxml.models.other_articulation import OtherArticulation
from musicxml.models.plop import Plop
from musicxml.models.scoop import Scoop
from musicxml.models.soft_accent import SoftAccent
from musicxml.models.spiccato import Spiccato
from musicxml.models.staccatissimo import Staccatissimo
from musicxml.models.staccato import Staccato
from musicxml.models.stress import Stress
from musicxml.models.strong_accent import StrongAccent
from musicxml.models.tenuto import Tenuto
from musicxml.models.unstress import Unstress


@dataclass(kw_only=True)
class Articulations:
    class Meta:
        name = "articulations"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    choice: list[
        Accent
        | StrongAccent
        | Staccato
        | Tenuto
        | DetachedLegato
        | Staccatissimo
        | Spiccato
        | Scoop
        | Plop
        | Doit
        | Falloff
        | BreathMark
        | Caesura
        | Stress
        | Unstress
        | SoftAccent
        | OtherArticulation
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "accent",
                    "type": Accent,
                },
                {
                    "name": "strong-accent",
                    "type": StrongAccent,
                },
                {
                    "name": "staccato",
                    "type": Staccato,
                },
                {
                    "name": "tenuto",
                    "type": Tenuto,
                },
                {
                    "name": "detached-legato",
                    "type": DetachedLegato,
                },
                {
                    "name": "staccatissimo",
                    "type": Staccatissimo,
                },
                {
                    "name": "spiccato",
                    "type": Spiccato,
                },
                {
                    "name": "scoop",
                    "type": Scoop,
                },
                {
                    "name": "plop",
                    "type": Plop,
                },
                {
                    "name": "doit",
                    "type": Doit,
                },
                {
                    "name": "falloff",
                    "type": Falloff,
                },
                {
                    "name": "breath-mark",
                    "type": BreathMark,
                },
                {
                    "name": "caesura",
                    "type": Caesura,
                },
                {
                    "name": "stress",
                    "type": Stress,
                },
                {
                    "name": "unstress",
                    "type": Unstress,
                },
                {
                    "name": "soft-accent",
                    "type": SoftAccent,
                },
                {
                    "name": "other-articulation",
                    "type": OtherArticulation,
                },
            ),
        },
    )
