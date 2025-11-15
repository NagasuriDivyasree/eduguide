from agents.controller_agent import ControllerAgent

def repl():
    agent = ControllerAgent()
    print("EduGuide Study Assistant Ready (local skeleton)!")
    print("Type 'exit' to quit.")
    while True:
        user = input("\nYou: ")
        if user.strip().lower() in ('exit','quit'):
            print('Goodbye!')
            break
        response = agent.handle(user)
        print("\nAgent:", response)

if __name__ == '__main__':
    repl()
