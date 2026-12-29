from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Condition
from mathml.models.org.w3.pkg_1998.math.math_ml import In
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Set


obj = Math(
    choice=[
        Set(
            bvar=[
                Bvar(
                    ci_or_semantics_or_degree=[
                        Ci(
                            content=[
                                'S',
                            ],
                            type_value='set'
                        ),
                    ]
                ),
            ],
            choice=[
                Condition(
                    choice=Apply(
                        choice=[
                            In(

                            ),
                            Ci(
                                content=[
                                    'S',
                                ]
                            ),
                            Ci(
                                content=[
                                    'T',
                                ],
                                type_value='list'
                            ),
                        ]
                    )
                ),
            ],
            choice_1=[
                Ci(
                    content=[
                        'S',
                    ]
                ),
            ]
        ),
    ]
)
