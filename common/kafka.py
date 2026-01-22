import json
import logging
from kafka import KafkaProducer
from kafka.errors import KafkaError
from django.conf import settings

logger = logging.getLogger(__name__)

class KafkaEventProducer:
    _producer = None

    @classmethod
    def get_producer(cls):
        if cls._producer is None:
            try:
                cls._producer = KafkaProducer(
                    bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
                    value_serializer=lambda v: json.dumps(v).encode('utf-8')
                )
            except Exception as e:
                logger.error(f"Failed to initialize Kafka producer: {e}")
        return cls._producer

    @classmethod
    def send_event(cls, topic: str, data: dict):
        producer = cls.get_producer()
        if not producer:
            logger.warning("Kafka producer not available, skipping event.")
            return

        try:
            future = producer.send(topic, data)
            # Fire and forget mostly, but we log errors asynchronously
            future.add_errback(lambda exc: logger.error(f"Kafka send failed: {exc}"))
        except KafkaError as e:
            logger.error(f"Failed to send Kafka event to topic {topic}: {e}")
