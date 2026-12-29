from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Condition
from mathml.models.org.w3.pkg_1998.math.math_ml import Fn
from mathml.models.org.w3.pkg_1998.math.math_ml import In
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Reln
from mathml.models.org.w3.pkg_1998.math.math_ml import Sum


obj = Math(
    choice=[
        Apply(
            choice=[
                Sum(

                ),
                Bvar(
                    ci_or_semantics_or_degree=[
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
                Condition(
                    choice=Reln(
                        choice=[
                            In(

                            ),
                            Ci(
                                content=[
                                    'x',
                                ]
                            ),
                            Ci(
                                content=[
                                    'B',
                                ],
                                type_value='set'
                            ),
                        ]
                    )
                ),
                Apply(
                    choice=[
                        Fn(
                            choice=Ci(
                                content=[
                                    'f',
                                ]
                            )
                        ),
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
