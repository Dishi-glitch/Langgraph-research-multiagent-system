from langgraph.graph import START, END, StateGraph
from src.utils.states import GenerateAnalystsState
from src.utils.nodes import create_analysts, human_feedback, dummy
from src.utils.edges import should_continue

# Small graph: analyst creation + approval loop, provided as a separate Studio graph.
builder = StateGraph(GenerateAnalystsState)
builder.add_node("create_analysts", create_analysts)
builder.add_node("human_feedback", human_feedback)
builder.add_node("dummy", dummy)
builder.add_edge(START, "create_analysts")
builder.add_edge("create_analysts", "human_feedback")
builder.add_conditional_edges("human_feedback", should_continue, ["create_analysts", "dummy"])
builder.add_edge("dummy", END)
# The node itself uses interrupt(), so do not add a second interrupt_before pause.
graph = builder.compile()
