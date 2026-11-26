from langgraph.graph import StateGraph, START, END
from src.utils.nodes import (
    create_analysts,
    human_feedback,
    write_report,
    write_introduction,
    write_conclusion,
    finalize_report,
)
from src.utils.states import ResearchGraphState
from src.answering_questions import interview_builder
from src.utils.edges import initiate_all_interviews

# Main research graph with analyst review, parallel interviews and parallel report-writing branches.
builder = StateGraph(ResearchGraphState)
builder.add_node("create_analysts", create_analysts)
builder.add_node("human_feedback", human_feedback)
builder.add_node("conduct_interview", interview_builder.compile())
builder.add_node("write_report", write_report)
builder.add_node("write_introduction", write_introduction)
builder.add_node("write_conclusion", write_conclusion)
builder.add_node("finalize_report", finalize_report)

builder.add_edge(START, "create_analysts")
builder.add_edge("create_analysts", "human_feedback")
builder.add_conditional_edges(
    "human_feedback", initiate_all_interviews, ["create_analysts", "conduct_interview"]
)
builder.add_edge("conduct_interview", "write_report")
builder.add_edge("conduct_interview", "write_introduction")
builder.add_edge("conduct_interview", "write_conclusion")
# Fan-in: finalization is reached once all three report-writing nodes have completed.
builder.add_edge(["write_conclusion", "write_report", "write_introduction"], "finalize_report")
builder.add_edge("finalize_report", END)

graph = builder.compile()
