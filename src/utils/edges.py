from typing import Literal
from langchain.messages import AIMessage, HumanMessage
from langgraph.types import Send
from src.utils.states import GenerateAnalystsState, InterviewState, ResearchGraphState


def should_continue(state: GenerateAnalystsState) -> Literal["create_analysts", "dummy"]:
    """Loop to analyst generation when feedback is provided; otherwise finish approval flow."""
    feedback = state.get("human_analyst_feedback")
    if feedback:
        if feedback.strip().lower() in {"perfect", "continue", "approved", "yes"}:
            return "dummy"
        return "create_analysts"
    return "dummy"


def route_messages(state: InterviewState, name: str = "expert") -> Literal["ask_question", "save_interview"]:
    """Continue the interview until its turn limit or closing phrase is reached."""
    messages = state.get("messages", [])
    max_num_turns = state.get("max_num_turns", 2)
    num_responses = sum(
        isinstance(message, AIMessage) and message.name == name for message in messages
    )

    if num_responses >= max_num_turns:
        return "save_interview"

    # After an answer, the analyst's preceding message is at -2.
    if len(messages) >= 2:
        last_question = messages[-2]
        content = getattr(last_question, "content", "")
        if isinstance(content, str) and "Thank you so much for your help" in content:
            return "save_interview"
    return "ask_question"



def initiate_all_interviews(state: ResearchGraphState):
    """Fan out interviews to analysts using LangGraph's Send API."""
    feedback = state.get("human_analyst_feedback")
    if feedback:
        return "create_analysts"

    topic = state["topic"]
    return [
        Send(
            "conduct_interview",
            {
                "analyst": analyst,
                "messages": [HumanMessage(content=f"So you said you were writing an article on {topic}?")],
                "context": [],
                "max_num_turns": 2,
            },
        )
        for analyst in state.get("analysts", [])
    ]
