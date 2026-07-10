import anthropic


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



#continues to check if a query said by the user is a complete sentence, if not it stores the text until more is said to complete it
def query_check(user_input):
    global currentQuery, currentInterrupt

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

