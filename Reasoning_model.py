import anthropic
from shared_state import bot_is_speaking

client = anthropic.Anthropic()
currentQuery = ""
currentInterrupt = ""

def is_query_complete(user_input):
    QUERY_COMPLETE = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=5,
        system= "You're checking transcripts from a voice assistant that uses silence "
    "detection to segment speech. The user may pause mid-thought, and each "
    "pause triggers a check like this one, with the transcript accumulating "
    "across multiple pauses into one growing string. "
    "Judge whether the CURRENT accumulated transcript sounds like the user "
    "has finished their turn and is ready for a response — even if it's "
    "informal, rhetorical, or ends with a question. Multiple complete "
    "sentences in a row, especially ending in a question, usually means "
    "they're done and waiting for you to respond. "
    "Only say INCOMPLETE if the transcript clearly trails off mid-clause "
    "(dangling conjunctions like 'and', 'so that', 'because', or an "
    "obviously unfinished setup). "
    "Respond with exactly one word: COMPLETE or INCOMPLETE. "
    "No punctuation, no explanation, nothing else.",
        messages=[{"role": "user", "content": user_input}],
    )
    answer = QUERY_COMPLETE.content[0].text.strip().upper()

    return answer

def is_interuption_valid(user_input):
    VALID_INTERUPTION = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=5,
        system= "The assistant is currently speaking. Given what the assistant was "
    "saying and what the user just said, determine whether the user's "
    "speech is a genuine interruption worth stopping for, or just a "
    "filler/backchannel sound (like 'mhm', 'yeah', 'uh huh', 'i agree') that doesn't "
    "require stopping. Respond with exactly one word: INTERRUPT or IGNORE. "
    "No punctuation, no explanation, nothing else.",
        messages=[{"role": "user", "content": user_input}],
    )
    answer = VALID_INTERUPTION.content[0].text.strip().upper()

    return answer


#continues to check if a query said by the user is a complete sentence, if not it stores the text until more is said to complete it
def query_check(user_input):
    global currentQuery, currentInterrupt
    if bot_is_speaking.is_set():
        if currentInterrupt != "":
            currentInterrupt = currentInterrupt + " " + user_input
        else:
            currentInterrupt = user_input

        is_valid = is_interuption_valid(user_input)
        if is_valid == "INTERUPT":
            print("INTERUPT")
            completeInterupt = currentInterrupt
            currentInterrupt = ""
            return completeInterupt, is_valid
        else:
            print("IGNORE")
            return False, is_valid
    else:
        if currentQuery != "":
            currentQuery = currentQuery + " " + user_input
        else:
            currentQuery = user_input

        is_complete = is_query_complete(currentQuery)

        if is_complete == "COMPLETE":
            print(currentQuery, "COMPLETE")
            completeQuery = currentQuery
            currentQuery = ""
            return completeQuery, is_complete

        elif is_complete == "INCOMPLETE":
            print(currentQuery, "INCOMPLETE")
            return False, is_complete

