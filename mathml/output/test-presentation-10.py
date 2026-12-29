from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Msub


obj = Math(
    choice=[
        Msub(
            choice=[
                Mi(
                    content=[
                        'x',
                    ]
                ),
                Mn(
                    content=[
                        'y',
                    ]
                ),
            ],
            subscriptshift='5pt'
        ),
    ]
)
