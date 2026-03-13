import os
from agent_team import create_planner_agent, create_worker_agent, create_critic_agent, create_lead_agent

def main():
    print("Initializing Agent Team without Document (General Knowledge Mode)")
    planner = create_planner_agent()
    worker = create_worker_agent()
    critic = create_critic_agent()
    
    lead_agent = create_lead_agent([planner, worker, critic])
    
    print("Team Initialized. Type 'exit' to quit.")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == 'exit':
            break
            
        print("\nLead Agent: Thinking...")
        response = lead_agent.run(user_input, stream=False)
        print(f"\nLead Agent: {response.content}")

if __name__ == "__main__":
    main()
