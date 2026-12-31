from __future__ import annotations

from dataclasses import dataclass, field

from tpdb.models.term_funapp import (
    TermApplication,
    TermFunapp,
    TermLambda,
)
from tpdb.models.var import Var


@dataclass(kw_only=True)
class Rhs:
    """
    :ivar funapp:
    :ivar var:
    :ivar lambda_value: the type is the type of the bound variable
    :ivar application: an application of a function (first term) on an
        argument (second term): (first second)
    """

    class Meta:
        name = "rhs"

    funapp: TermFunapp | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    var: Var | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    lambda_value: TermLambda | None = field(
        default=None,
        metadata={
            "name": "lambda",
            "type": "Element",
        },
    )
    application: TermApplication | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
