import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TYPE_CHART_PATH = PROJECT_ROOT / "Lua" / "data" / "type_chart.json"

with TYPE_CHART_PATH.open("r", encoding="utf-8") as file:
    typeChart =json.load(file)

def calculateEffectiveness(attackingType, defendingTypes):
    effectiveness = 1

    for defendingType in defendingTypes:
        multiplier = typeChart[attackingType].get(defendingType, 1)
        effectiveness = multiplier * effectiveness

    return effectiveness
    
print(calculateEffectiveness("Fire", ["Grass"]))
print(calculateEffectiveness("Fire", ["Grass", "Steel"]))
print(calculateEffectiveness("Fire", ["Grass", "Water"]))
print(calculateEffectiveness("Fire", ["Water", "Dragon"]))
print(calculateEffectiveness("Electric", ["Water", "Ground"]))

def getWeaknesses(defendingTypes): 
    weaknesses = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if multiplier > 1 :
            weaknesses[attackingType] = multiplier

    return weaknesses 

print(getWeaknesses(["Fire", "Fighting"]))
print(getWeaknesses(["Grass", "Steel"]))
print(getWeaknesses(["Electric"]))

def getResistances(defendingTypes): 
    resistances = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if 0 < multiplier < 1 :
            resistances[attackingType] = multiplier

    return resistances 

print(getResistances(["Fire", "Fighting"]))
print(getResistances(["Grass", "Steel"]))
print(getResistances(["Ghost"]))

def getImmunities(defendingTypes): 
    immunities = {}

    for attackingType in typeChart:
        multiplier = calculateEffectiveness(attackingType, defendingTypes)
        if multiplier == 0 :
            immunities[attackingType] = multiplier

    return immunities 

print(getImmunities(["Ghost"]))
print(getImmunities(["Grass", "Steel"]))
print(getImmunities(["Normal", "Ghost"]))
print(getImmunities(["Fire", "Fighting"]))