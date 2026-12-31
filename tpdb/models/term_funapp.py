from __future__ import annotations

from dataclasses import dataclass, field

from tpdb.models.name import Name
from tpdb.models.type_mod import Type
from tpdb.models.var import Var


@dataclass(kw_only=True)
class TermFunapp:
    class Meta:
        global_type = False

    name: Name = field(
        metadata={
            "type": "Element",
        }
    )
    arg: list[TermFunappArg] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class TermLambda:
    """
    :ivar var:
    :ivar type_value:
    :ivar funapp:
    :ivar lambda_value: the type is the type of the bound variable
    :ivar application: an application of a function (first term) on an
        argument (second term): (first second)
    """

    class Meta:
        global_type = False

    var: list[Var] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    type_value: Type = field(
        metadata={
            "name": "type",
            "type": "Element",
        }
    )
    funapp: TermFunapp | None = field(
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


@dataclass(kw_only=True)
class TermApplication:
    """
    :ivar funapp:
    :ivar var:
    :ivar lambda_value: the type is the type of the bound variable
    :ivar application: an application of a function (first term) on an
        argument (second term): (first second)
    """

    class Meta:
        global_type = False

    funapp: list[TermFunapp] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 2,
        },
    )
    var: list[Var] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 2,
        },
    )
    lambda_value: list[TermLambda] = field(
        default_factory=list,
        metadata={
            "name": "lambda",
            "type": "Element",
            "max_occurs": 2,
        },
    )
    application: list[TermApplication] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class TermFunappArg:
    """
    :ivar funapp:
    :ivar var:
    :ivar lambda_value: the type is the type of the bound variable
    :ivar application: an application of a function (first term) on an
        argument (second term): (first second)
    """

    class Meta:
        global_type = False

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
