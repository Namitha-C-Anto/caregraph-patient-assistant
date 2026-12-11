import pytest
from pydantic import ValidationError
from care_graph.state import State


def test_missing_patient_id_is_rejected():
    with pytest.raises(ValidationError, match="patient_id"):
        State(messages=["hi"])


def test_empty_patient_id_is_rejected():
    with pytest.raises(ValidationError, match="patient_id"):
        State(messages=["hi"], patient_id="")


def test_whitespace_string_patient_id_is_rejected():
    with pytest.raises(ValidationError, match="patient_id"):
        State(messages=["hi"], patient_id="  ")


def test_padded_id_accepted():
    state = State(messages=["hi"], patient_id=" A100 ")
    assert state.patient_id == "A100"


def test_invalid_route_is_rejected():
    with pytest.raises(ValidationError, match="route"):
        State(messages=["hi"], patient_id="A100", route="banana")


def test_missing_messages_is_rejected():
    with pytest.raises(ValidationError, match="messages"):
        State(patient_id="A123")


def test_optional_fields_default_none():
    state = State(messages=["hi"], patient_id="A100")

    assert state.patient_id == "A100"
    assert state.route is None
    assert state.sql_result is None
    assert state.rag_result is None
    assert state.refusal_message is None
    assert state.final_answer is None


@pytest.mark.parametrize("route", ["sql", "rag", "both", "refuse"])
def test_valid_route_is_accepted(route):
    state = State(messages=["hi"], patient_id="A100", route=route)
    assert state.route == route
