import json
import logging
from kafka import KafkaConsumer
from django.conf import settings
from .models import AuditLog

logger = logging.getLogger(__name__)

class AuditConsumerService:
    def __init__(self):
        self.consumer = KafkaConsumer(
            'transaction-events',
            bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
            auto_offset_reset='earliest',
            enable_auto_commit=True,
            group_id='audit-log-group',
            value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )

    def start_listening(self):
        logger.info("Starting Audit Consumer...")
        for message in self.consumer:
            try:
                data = message.value
                logger.info(f"Received event: {data}")
                
                AuditLog.objects.create(
                    event_type=data.get('event_type', 'UNKNOWN'),
                    transaction_id=data.get('transaction_id'),
                    details=data
                )
            except Exception as e:
                logger.error(f"Error processing message: {e}")
