import pika
from models import Contact

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)

channel = connection.channel()

channel.queue_declare(queue="email_queue")

def send_email(contact):
    print(f"Sending email to {contact.fullname} ({contact.email})")
    print("Email sent successfully!")
    

def callback(ch, method, properties, body):
    contact_id = body.decode()

    contact = Contact.objects(id=contact_id).first()

    if contact:
        send_email(contact)
        contact.sent = True
        contact.save()

    ch.basic_ack(delivery_tag=method.delivery_tag)
print("Waiting for messages...")

channel.basic_qos(prefetch_count=1)
    
channel.basic_consume(
    queue="email_queue",
    on_message_callback=callback
    )



channel.start_consuming()