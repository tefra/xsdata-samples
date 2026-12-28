from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.adm import Adm
from voko.models.bld import Bld
from voko.models.dif import Dif
from voko.models.ekz import (
    Ekz,
    Ref,
    Refgrp,
    Trd,
    Trdgrp,
)
from voko.models.fnt import Fnt
from voko.models.gra import Gra
from voko.models.lstref import Lstref
from voko.models.mlg import Mlg
from voko.models.rim import Rim
from voko.models.snc import Snc
from voko.models.subdrv import Subdrv
from voko.models.tezrad import Tezrad
from voko.models.url import Url
from voko.models.uzo import Uzo
from voko.models.var import Kap


@dataclass(kw_only=True)
class Drv:
    class Meta:
        name = "drv"

    mrk: str = field(
        metadata={
            "type": "Attribute",
            "id": True,
        }
    )
    kap: Kap = field(
        metadata={
            "type": "Element",
        }
    )
    choice: list[
        Subdrv
        | Snc
        | Fnt
        | Gra
        | Uzo
        | Dif
        | Ekz
        | Rim
        | Ref
        | Refgrp
        | Trd
        | Trdgrp
        | Bld
        | Adm
        | Url
        | Mlg
        | Lstref
        | Tezrad
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "subdrv",
                    "type": Subdrv,
                },
                {
                    "name": "snc",
                    "type": Snc,
                },
                {
                    "name": "fnt",
                    "type": Fnt,
                },
                {
                    "name": "gra",
                    "type": Gra,
                },
                {
                    "name": "uzo",
                    "type": Uzo,
                },
                {
                    "name": "dif",
                    "type": Dif,
                },
                {
                    "name": "ekz",
                    "type": Ekz,
                },
                {
                    "name": "rim",
                    "type": Rim,
                },
                {
                    "name": "ref",
                    "type": Ref,
                },
                {
                    "name": "refgrp",
                    "type": Refgrp,
                },
                {
                    "name": "trd",
                    "type": Trd,
                },
                {
                    "name": "trdgrp",
                    "type": Trdgrp,
                },
                {
                    "name": "bld",
                    "type": Bld,
                },
                {
                    "name": "adm",
                    "type": Adm,
                },
                {
                    "name": "url",
                    "type": Url,
                },
                {
                    "name": "mlg",
                    "type": Mlg,
                },
                {
                    "name": "lstref",
                    "type": Lstref,
                },
                {
                    "name": "tezrad",
                    "type": Tezrad,
                },
            ),
        },
    )
