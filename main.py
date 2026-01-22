import os
import django
import sys

def main():
    print("Starting Digital Account Platform - Audit Consumer...")
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        django.setup()
    except Exception as e:
        print(f"Error setting up Django: {e}")
        sys.exit(1)

    try:
        from auditing.services import AuditConsumerService
        consumer = AuditConsumerService()
        consumer.start_listening()
    except KeyboardInterrupt:
        print("\nStopping consumer...")
    except Exception as e:
        print(f"Error running consumer: {e}")

if __name__ == "__main__":
    main()
