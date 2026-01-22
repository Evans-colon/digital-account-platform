from django.core.management.base import BaseCommand
from auditing.services import AuditConsumerService

class Command(BaseCommand):
    help = 'Runs the Kafka consumer for auditing'

    def handle(self, *args, **options):
        consumer = AuditConsumerService()
        consumer.start_listening()
