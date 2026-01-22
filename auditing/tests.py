from django.test import TransactionTestCase
from unittest.mock import MagicMock, patch
from .services import AuditConsumerService
from .models import AuditLog
import json

class AuditConsumerTests(TransactionTestCase):
    def setUp(self):
        # Mock the KafkaConsumer class used in services.py
        self.kafka_patcher = patch('auditing.services.KafkaConsumer')
        self.mock_kafka_consumer_cls = self.kafka_patcher.start()
        self.mock_consumer_instance = MagicMock()
        self.mock_kafka_consumer_cls.return_value = self.mock_consumer_instance
    
    def tearDown(self):
        self.kafka_patcher.stop()

    def test_consume_transaction_event_success(self):
        """Test processing a valid transaction event creates an AuditLog."""
        
        # Setup mock message
        event_data = {
            "event_type": "TRANSFER_COMPLETED",
            "transaction_id": 123,
            "sender": "ACC1",
            "receiver": "ACC2",
            "amount": "50.00",
            "timestamp": "2024-01-01 10:00:00"
        }
        
        # Mock message object
        mock_message = MagicMock()
        mock_message.value = event_data
        
        # Configure consumer to yield one message and then stop (simulate stream end)
        # In a real loop it would block, but for test we iterate once
        self.mock_consumer_instance.__iter__.return_value = iter([mock_message])
        
        service = AuditConsumerService()
        service.start_listening()
        
        # Verify AuditLog created
        log = AuditLog.objects.first()
        self.assertIsNotNone(log)
        self.assertEqual(log.event_type, "TRANSFER_COMPLETED")
        self.assertEqual(log.transaction_id, 123)
        self.assertEqual(log.details, event_data)

    def test_consume_malformed_event_handled_gracefully(self):
        """Test that processing errors are caught and don't crash the consumer loop."""
        
        # Setup mock messages: one bad, one good to ensure loop continues (though relying on implementation detail of loop)
        # Ideally we test that it logs error and doesn't crash.
        
        # If the service raises exception, this test will fail. 
        # We'll return a malformed message that might cause an error if accessed incorrectly, 
        # but in our service we just use .get() mostly.
        # Let's simulate an exception during processing.
        
        mock_message_bad = MagicMock()
        # triggering an error when accessing value to simulate serialization error or similar logic error
        # But our service does `data = message.value`.
        # Let's make message.value return something that breaks downstream if we want, 
        # or we can mock AuditLog.objects.create to raise exception.
        
        mock_message_bad.value = {"event_type": "BAD_EVENT"}
        
        # We will mock AuditLog.create to raise an exception for the first call
        with patch('auditing.models.AuditLog.objects.create') as mock_create:
            mock_create.side_effect = [Exception("Database Error"), MagicMock()]
            
            self.mock_consumer_instance.__iter__.return_value = iter([mock_message_bad, mock_message_bad])
            
            service = AuditConsumerService()
            # Should not raise exception
            service.start_listening()
            
            # Verify we tried twice
            self.assertEqual(mock_create.call_count, 2)

