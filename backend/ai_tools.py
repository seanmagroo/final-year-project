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

def getPartySummary():
    party = getLiveParty()
    summary = []

    fields = ["name", "types", "level", "currentHp", "maxHp", "status", "weaknesses", "resistances", "immunities"]
    
    for pokemon in party:
        pokemonSummary = {}

        for field in fields: 
            pokemonSummary[field] = pokemon[field]

        summary.append(pokemonSummary)
    
    return summary

def executeTool(toolName):
    if toolName == "get_party":
        return getPartySummary()

    raise ValueError("Unknown tool")