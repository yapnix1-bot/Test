
# ==================================
# NOVA AI - Version 0.1
# Project: NOVA
# ==================================

print("================================")
print("          NOVA AI")
print("     Your AI journey begins")
print("================================")
print()

print("NOVA: Hello! Welcome to NOVA.")
print("NOVA: I'm your first AI prototype.")
print("NOVA: Type 'exit' to stop.")
print()

while True:

    message = input("YOU: ").strip()

    if not message:
        continue

    if message.lower() == "exit":
        print("NOVA: Goodbye!")
        break

    elif message.lower() in ["hello", "hi", "hey"]:
        print("NOVA: Hello! How can I help?")

    elif "your name" in message.lower():
        print("NOVA: My name is NOVA.")

    elif "who created you" in message.lower():
        print("NOVA: I am an AI project being developed independently.")

    else:
        print("NOVA: I received your message:", message)
        print("NOVA: Real AI model integration is coming soon.")

    print()

