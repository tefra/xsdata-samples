from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HandlerAdviceChainType
from spring.models.org.springframework.schema.integration import HandlerRetryAdvice
from spring.models.org.springframework.schema.integration import RetryAdviceType
from spring.models.org.springframework.schema.integration import ServiceActivator


obj = Beans(
    choice=[
        HandlerRetryAdvice(
            id='a1'
        ),
        HandlerRetryAdvice(
            max_retries='4',
            id='a2'
        ),
        HandlerRetryAdvice(
            fixed_back_off_or_exponential_back_off=RetryAdviceType.FixedBackOff(

            ),
            max_retries='5',
            id='a3'
        ),
        HandlerRetryAdvice(
            fixed_back_off_or_exponential_back_off=RetryAdviceType.FixedBackOff(
                interval='1234'
            ),
            max_retries='6',
            id='a4'
        ),
        HandlerRetryAdvice(
            fixed_back_off_or_exponential_back_off=RetryAdviceType.ExponentialBackOff(

            ),
            max_retries='7',
            id='a5'
        ),
        HandlerRetryAdvice(
            fixed_back_off_or_exponential_back_off=RetryAdviceType.ExponentialBackOff(
                initial='1000',
                multiplier='3.0',
                maximum='10000',
                jitter='6'
            ),
            max_retries='8',
            id='a6'
        ),
        HandlerRetryAdvice(
            recovery_channel='inputChannel',
            send_timeout='4567',
            id='a7'
        ),
        Channel(
            id='inputChannel'
        ),
        ServiceActivator(
            id='sa1',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        Ref(
                            bean='a1'
                        ),
                    ]
                ),
            ],
            expression_attribute="'expression'",
            input_channel='inputChannel'
        ),
        ServiceActivator(
            id='sa2',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        RetryAdviceType(
                            max_retries='9'
                        ),
                    ]
                ),
            ],
            expression_attribute="'expression'",
            input_channel='inputChannel'
        ),
        ServiceActivator(
            id='saDefaultRetry',
            choice=[
                HandlerAdviceChainType(
                    ref_or_other_element_or_retry_advice=[
                        RetryAdviceType(

                        ),
                    ]
                ),
            ],
            expression_attribute="'expression'",
            input_channel='inputChannel'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
