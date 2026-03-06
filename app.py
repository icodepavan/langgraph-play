"""LangGraph Play - A simple graph with conditional routing between Cricket and Badminton nodes."""

import random
from typing import TypedDict

from langgraph.graph import END, StateGraph


class PlayState(TypedDict):
    """State for the play graph with a message attribute."""

    message: str


def start_play(state: PlayState) -> PlayState:
    """Start node that receives the initial message and updates the state."""
    print(f"[startPlay] Incoming message: {state['message']}")
    updated_message = f"{state['message']} -> startPlay says: Let's pick a sport!"
    print(f"[startPlay] Updated message: {updated_message}")
    return {"message": updated_message}


def play_cricket(state: PlayState) -> PlayState:
    """Cricket node that processes the message and updates the state."""
    print(f"[playCricket] Incoming message: {state['message']}")
    updated_message = f"{state['message']} -> playCricket says: Hit a six! Cricket is amazing!"
    print(f"[playCricket] Updated message: {updated_message}")
    return {"message": updated_message}


def play_badminton(state: PlayState) -> PlayState:
    """Badminton node that processes the message and updates the state."""
    print(f"[playBadminton] Incoming message: {state['message']}")
    updated_message = f"{state['message']} -> playBadminton says: Smash! Badminton is thrilling!"
    print(f"[playBadminton] Updated message: {updated_message}")
    return {"message": updated_message}


def route_sport(state: PlayState) -> str:
    """Randomly decide whether to play Cricket or Badminton."""
    choice = random.choice(["playCricket", "playBadminton"])
    print(f"[Conditional Edge] Randomly chose: {choice}")
    return choice


def build_graph() -> StateGraph:
    """Build and compile the LangGraph state graph."""
    graph = StateGraph(PlayState)

    # Add nodes
    graph.add_node("startPlay", start_play)
    graph.add_node("playCricket", play_cricket)
    graph.add_node("playBadminton", play_badminton)

    # Set entry point
    graph.set_entry_point("startPlay")

    # Add conditional edge from startPlay to either playCricket or playBadminton
    graph.add_conditional_edges(
        "startPlay",
        route_sport,
        {
            "playCricket": "playCricket",
            "playBadminton": "playBadminton",
        },
    )

    # Both sport nodes lead to END
    graph.add_edge("playCricket", END)
    graph.add_edge("playBadminton", END)

    return graph.compile()


def main() -> None:
    """Main entry point - takes user input and executes the graph."""
    app = build_graph()

    print("=" * 60)
    print("Welcome to LangGraph Play!")
    print("Type a message and the graph will execute.")
    print("Type 'quit' or 'exit' to stop.")
    print("=" * 60)

    while True:
        user_input = input("\nEnter your message: ").strip()

        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        if not user_input:
            print("Please enter a non-empty message.")
            continue

        print(f"\n{'—' * 40}")
        print("Executing graph...")
        print(f"{'—' * 40}")

        result = app.invoke({"message": user_input})

        print(f"\n{'—' * 40}")
        print(f"Final state message: {result['message']}")
        print(f"{'—' * 40}")


if __name__ == "__main__":
    main()
