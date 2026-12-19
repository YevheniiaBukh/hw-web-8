import os
from dotenv import load_dotenv
from mongoengine import connect, Document, StringField, ListField, ReferenceField

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
print("URI loaded:", bool(MONGO_URI))
connect(host=MONGO_URI)
print("Successfully connected to MongoDB Atlas!")


class Author(Document):
    fullname = StringField(required=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()
    
class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author, required=True)
    quote = StringField(required=True)