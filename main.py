from models import Quote, Author

while True:
    command = input("Entercommand (name:, tag:, tags:, or exit): ")
    
    if command == "exit":
        print("The program is finalised.")
        break
    
    if command.startswith("name:"):
        author_name = command[5:].strip()
        
        author = Author.objects(fullname=author_name).first()
        quotes = Quote.objects(author=author) if author else []
        
        for quote in quotes:
            print(quote.quote)
            
    elif command.startswith("tag:"):
        tag = command[4:].strip()
        
        quotes = Quote.objects(tags=tag)
        
        for quote in quotes:
            print(quote.quote)
            
    elif command.startswith("tags:"):
        tags = command[5:].split(",")

        quotes = Quote.objects(tags__in=tags)

        for quote in quotes:
            print(quote.quote)
    
    else:
        print('Unknown command. Please try again.')