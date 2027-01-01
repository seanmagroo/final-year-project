import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TYPE_CHART_PATH = PROJECT_ROOT / "Lua" / "data" / "type_chart.json"

with TYPE_CHART_PATH.open("r", encoding="utf-8") as file:
    typeChart =json.load(file)

def calculateEffectiveness(attackingType, defendingTypes):
    effectiveness = 1
    
    if attackingType not in typeChart:
        raise ValueError("Invalid attacking type")
    
    if len(defendingTypes) < 1 or len(defendingTypes) > 2:
        raise ValueError("Pokemon must have one or two defending types")

    if len(defendingTypes) != len(set(defendingTypes)):
        raise ValueError("Pokemon cannot have two duplicate defending types")

    
    for defendingType in defendingTypes:
        if defendingType not in typeChart:
            raise ValueError("Invalid defending type")
        
        multiplier = typeChart[attackingType].get(defendingType, 1)
        effectiveness = multiplier * effectiveness

    return effectiveness

def getWeaknesses(defendingTypes): 
    weaknesses = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if multiplier > 1 :
            weaknesses[attackingType] = multiplier

    return weaknesses 

def getResistances(defendingTypes): 
    resistances = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if 0 < multiplier < 1 :
            resistances[attackingType] = multiplier

    return resistances 

def getImmunities(defendingTypes): 
    immunities = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if multiplier == 0 :
            immunities[attackingType] = multiplier

    return immunities 