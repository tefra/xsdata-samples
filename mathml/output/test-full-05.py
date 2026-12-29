from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Bind
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Cn
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import Math


obj = Math(
    choice=[
        Cn(
            content=[
                '9',
            ],
            id='gg',
            type_value='integer'
        ),
        Bind(
            choice=[
                Csymbol(
                    content=[
                        'forall',
                    ],
                    cd='quant1'
                ),
                Bvar(
                    ci_or_semantics_or_degree=[
                        Ci(
                            content=[
                                'x',
                            ],
                            id='var-x'
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Csymbol(
                            content=[
                                'lt',
                            ],
                            cd='relation1'
                        ),
                        Ci(
                            content=[
                                'x',
                            ],
                            xref='var-x'
                        ),
                        Cn(
                            content=[
                                '1',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
