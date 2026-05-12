def chatbot():
    print("Customer Support Chatbot")
    print("Type 'bye' to exit")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! How can I help you?")

        elif "product" in user:
            print("Bot: We have mobiles, laptops, and accessories available.")

        elif "price" in user:
            print("Bot: Prices depend on the product. Please specify the item.")

        elif "order" in user:
            print("Bot: Your order will be delivered within 3-5 working days.")

        elif "payment" in user:
            print("Bot: We accept UPI, Credit Card, Debit Card, and Net Banking.")

        elif "refund" in user:
            print("Bot: Refunds are processed within 7 working days.")

        elif "contact" in user:
            print("Bot: You can contact us at support@example.com")

        elif user == "bye":
            print("Bot: Thank you! Visit again.")
            break

        else:
            print("Bot: Sorry, I did not understand that.")

chatbot()