from typing import Annotated, Literal
from pydantic import BaseModel, Field, StringConstraints
from langgraph.graph.message import add_messages


class State(BaseModel):
    messages: Annotated[list, add_messages]
    patient_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    route: Literal["rag", "sql", "both", "refuse"] | None = None
    sql_result: str | None = None
    rag_result: str | None = None
    refusal_message: str | None = None
    final_answer: str | None = None
