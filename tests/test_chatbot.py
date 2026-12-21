from chatbot import Chatbot

def test_greeting_case_insensitive():
    b=Chatbot(); b.respond("GOOD MORNING"); assert b.history[-1]["role"] == "assistant" and b.predict_intent("GOOD MORNING") == "greeting"
def test_goodbye_intent():
    b=Chatbot(); b.respond("bye"); assert b.predict_intent("bye") == "goodbye" and b.history[-1]["role"] == "assistant"
def test_name_intent():
    assert "WelBot" in Chatbot().respond("what is your name?")
def test_help_intent():
    assert "I can discuss" in Chatbot().respond("help")
def test_typo_tolerant_greeting():
    assert Chatbot().predict_intent("helllo") == "greeting"
def test_contextual_followup():
    b=Chatbot(); b.respond("study tips")
    assert "Python" in b.respond("Python")
def test_unknown_fallback():
    assert "not sure" in Chatbot().respond("quantum banana submarine")
def test_empty_input():
    assert "Please enter" in Chatbot().respond("   ")
def test_reset_history_and_context():
    b=Chatbot(); b.respond("study tips"); b.reset()
    assert b.history == [] and b.context == {}
