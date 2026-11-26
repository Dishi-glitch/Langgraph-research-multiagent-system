from dotenv import load_dotenv
from langchain.messages import SystemMessage, HumanMessage
from langchain_core.messages import get_buffer_string
from langchain_tavily import TavilySearch
from langgraph.types import interrupt

from src.utils.states import GenerateAnalystsState, InterviewState, ResearchGraphState, SearchQuery
from src.utils.objects import Perspectives, Analyst
from src.utils.models import llm
from src.utils.prompts import (
    analyst_instructions,
    question_instructions,
    answer_instructions,
    section_writer_instructions,
    report_writer_instructions,
    intro_conclusion_instructions,
    search_instructions,
)

load_dotenv()
tavily_search = TavilySearch(max_results=3)


def create_analysts(state: GenerateAnalystsState):
    """Create analyst personas from the topic and optional user feedback."""
    topic = state["topic"]
    max_analysts = state["max_analysts"]
    feedback = state.get("human_analyst_feedback", "")
    structured_llm = llm.with_structured_output(Perspectives)
    system_message = analyst_instructions.format(
        topic=topic, human_analyst_feedback=feedback, max_analysts=max_analysts
    )
    result = structured_llm.invoke(
        [SystemMessage(content=system_message), HumanMessage(content="Generate the set of analysts.")]
    )
    return {"analysts": result.analysts}



def human_feedback(state: GenerateAnalystsState):
    """Pause for user approval or revision notes; normalize approval to None."""
    feedback = interrupt(
        {
            "question": "Are these analysts okay?",
            "analysts": [
                analyst.model_dump() if hasattr(analyst, "model_dump") else analyst
                for analyst in state.get("analysts", [])
            ],
            "instructions": "Return feedback to regenerate analysts, or return empty/perfect/continue to approve.",
        }
    )
    if feedback is None:
        return {"human_analyst_feedback": None}
    if isinstance(feedback, str):
        feedback = feedback.strip()
        if not feedback or feedback.lower() in {"perfect", "continue", "approved", "yes"}:
            return {"human_analyst_feedback": None}
        return {"human_analyst_feedback": feedback}
    # Unknown response types are not treated as approval; stringify to request clarification/regeneration.
    return {"human_analyst_feedback": str(feedback)}


def dummy(state: GenerateAnalystsState):
    """No-op node for the small analyst-approval graph's terminal branch."""
    return {}


def generate_question(state: InterviewState):
    analyst = state["analyst"]
    if isinstance(analyst, dict):
        analyst = Analyst.model_validate(analyst)
    system_message = question_instructions.format(goals=analyst.persona)
    question = llm.invoke([SystemMessage(content=system_message), *state["messages"]])
    return {"messages": [question]}



def search_web(state: InterviewState):
    """Retrieve web documents for the latest interview question."""
    structured_llm = llm.with_structured_output(SearchQuery)
    query = structured_llm.invoke([SystemMessage(content=search_instructions), *state["messages"]])
    data = tavily_search.invoke({"query": query.search_query})
    search_docs = data.get("results", data) if isinstance(data, dict) else data
    formatted_docs = "\n\n---\n\n".join(
        f'<Document href="{doc.get("url", "")}"/>\n{doc.get("content", "")}\n</Document>'
        for doc in search_docs
    )
    return {"context": [formatted_docs]}



def generate_answer(state: InterviewState):
    analyst = state["analyst"]
    if isinstance(analyst, dict):
        analyst = Analyst.model_validate(analyst)
    context = "\n\n".join(state.get("context", []))
    system_message = answer_instructions.format(goals=analyst.persona, context=context)
    answer = llm.invoke([SystemMessage(content=system_message), *state["messages"]])
    answer.name = "expert"
    return {"messages": [answer]}



def save_interview(state: InterviewState):
    """Convert the interview messages into a transcript string."""
    return {"interview": get_buffer_string(state["messages"])}



def write_section(state: InterviewState):
    """Write one report section from the retrieved context/interview record."""
    analyst = state["analyst"]
    if isinstance(analyst, dict):
        analyst = Analyst.model_validate(analyst)
    context = "\n\n".join(state.get("context", []))
    interview = state.get("interview", "")
    system_message = section_writer_instructions.format(focus=analyst.description)
    section = llm.invoke(
        [SystemMessage(content=system_message),
         HumanMessage(content=f"Interview transcript:\n{interview}\n\nRetrieved source context:\n{context}\n\nWrite the section based on the source context and interview.")]
    )
    return {"sections": [section.content]}



def write_report(state: ResearchGraphState):
    sections = state.get("sections", [])
    topic = state["topic"]
    combined_sections = "\n\n".join(str(section) for section in sections)
    system_message = report_writer_instructions.format(topic=topic, context=combined_sections)
    report = llm.invoke(
        [SystemMessage(content=system_message), HumanMessage(content="Write a report based upon these memos.")]
    )
    return {"content": report.content}



def write_introduction(state: ResearchGraphState):
    combined_sections = "\n\n".join(str(section) for section in state.get("sections", []))
    instructions = intro_conclusion_instructions.format(
        topic=state["topic"], formatted_str_sections=combined_sections
    )
    intro = llm.invoke([SystemMessage(content=instructions), HumanMessage(content="Write the report introduction.")])
    return {"introduction": intro.content}



def write_conclusion(state: ResearchGraphState):
    combined_sections = "\n\n".join(str(section) for section in state.get("sections", []))
    instructions = intro_conclusion_instructions.format(
        topic=state["topic"], formatted_str_sections=combined_sections
    )
    conclusion = llm.invoke([SystemMessage(content=instructions), HumanMessage(content="Write the report conclusion.")])
    return {"conclusion": conclusion.content}



def finalize_report(state: ResearchGraphState):
    """Combine the generated intro, main report, conclusion and source list."""
    content = state.get("content", "")
    prefix = "## Insights"
    if content.startswith(prefix):
        content = content[len(prefix):].lstrip()
    sources = None
    source_heading = "\n## Sources\n"
    if source_heading in content:
        content, sources = content.split(source_heading, 1)
    final_report = (
        state.get("introduction", "") + "\n\n---\n\n" + content.strip()
        + "\n\n---\n\n" + state.get("conclusion", "")
    )
    if sources is not None:
        final_report += "\n\n## Sources\n" + sources.strip()
    return {"final_report": final_report}
