
print("NOVA AI")
print("Version 0.1")
print("NOVA development has started!")

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("NOVA: Goodbye!")
        break

    print("NOVA: Message received:", message)
