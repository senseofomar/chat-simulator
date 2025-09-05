def chatbot():
    history = []
    print("💬 Chat Simulator (type 'history' to view, 'quit' to exit)")
    while True:
        user_input = input("you : ")

        if user_input.lower() in ("quit", "q", "exit"):
            print("bye bye")
            break

        if user_input.lower() in ("chat-history", ):
            chat_history = get_chat_history(history)
            print(chat_history)
        history.append({"role" : "user", "message" :user_input})

        response = f"i have heard you say that :  '{user_input}'"
        history.append({"role": "bot", "message": response})



def get_chat_history(history):
    lines = ["\n Chat history :"]
    for i, msg in enumerate(history, start =1):
        lines.append(f"{i}. {msg["role"].capitalize()}:{msg["message"]}")
    return "\n".join(lines)

def main():
    chatbot()

if __name__ =="__main__":
    main()


