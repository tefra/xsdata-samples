from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfrac
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import TokenAttMathvariant


obj = Math(
    choice=[
        Mrow(
            choice=[
                Mi(
                    content=[
                        'x',
                    ]
                ),
                Mo(
                    mathcolor='#BBB',
                    mathsize='3',
                    content=[
                        '+',
                    ]
                ),
                Mi(
                    mathcolor='red',
                    content=[
                        'y',
                    ]
                ),
                Mo(
                    content=[
                        '-',
                    ]
                ),
                Mfrac(
                    choice=[
                        Mn(
                            mathvariant=TokenAttMathvariant.BOLD,
                            content=[
                                '1',
                            ]
                        ),
                        Mn(
                            mathvariant=TokenAttMathvariant.DOUBLE_STRUCK,
                            content=[
                                '2',
                            ]
                        ),
                    ],
                    linethickness='2pt'
                ),
            ]
        ),
    ]
)
