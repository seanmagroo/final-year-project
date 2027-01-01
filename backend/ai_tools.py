from party_service import getLiveParty

tools = [
    {
        "type": "function",
        "name": "get_party",
        "description": "Retrieve player's current Pokemon party from game.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    }
]

def executeTool(toolName):
    if toolName == "get_party":
        return getLiveParty()

    raise ValueError("Unknown tool")