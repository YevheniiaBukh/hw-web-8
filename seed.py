import json

from pathlib import Path
from models import Author, Quote

Quote.objects.delete()
Author.objects.delete()


with open(Path(__file__).parent / "authors.json", "r", encoding="utf-8") as file:
    authors_data = json.load(file)
    
for author_data in authors_data:
    author = Author(**author_data)
    author.save()
    
print("Authors successfully loaded!")


with open(Path(__file__).parent / "quotes.json", "r", encoding="utf-8") as file:
    quotes_data = json.load(file)
    
for quote_data in quotes_data:
    author_name = quote_data["author"]
    author = Author.objects(fullname=author_name).first()
    
    if author:
        quote = Quote(
            tags=quote_data["tags"],
            author=author,
            quote=quote_data["quote"]
        )
        quote.save()
    
print("Qoutess successfully loaded!")