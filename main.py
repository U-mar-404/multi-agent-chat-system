"""
Multi-Agent Chat System - Main Entry Point
Handles user input and coordinates agent interactions
"""

from agents import Coordinator
from memory import Memory
import json
import sys


def print_header():
    """Display system header"""
    print("=" * 60)
    print("Multi-Agent Chat System")
    print("=" * 60)
    print("Type 'exit' to quit, 'history' to see past queries\n")


def main():
    """Main execution loop"""
    print_header()
    
    # Initialize system components
    coordinator = Coordinator()
    memory = Memory()
    
    while True:
        try:
            # Get user input
            user_query = input("\n[USER] Enter your query: ").strip().lower()
            
            if not user_query:
                continue
                
            if user_query.lower() == 'exit':
                print("\nThank you for using the Multi-Agent Chat System!")
                break
                
            if user_query.lower() == 'history':
                history = memory.get_all_history()
                if history:
                    print("\n--- Query History ---")
                    for i, entry in enumerate(history, 1):
                        print(f"{i}. Q: {entry['query']}")
                        print(f"   A: {entry['answer'][:100]}...")
                else:
                    print("\nNo history available yet.")
                continue
            
            # Process query through coordinator
            print("\n[SYSTEM] Processing query through multi-agent system...\n")
            response = coordinator.process_query(user_query, memory)
            
            # Display response
            print(f"\n[FINAL ANSWER] {response}\n")
            
            # Store in memory
            memory.store_interaction(user_query, response)
            print("[SYSTEM] Interaction stored in memory.")
            
        except KeyboardInterrupt:
            print("\n\nSystem interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {str(e)}")
            continue


if __name__ == "__main__":
    main()