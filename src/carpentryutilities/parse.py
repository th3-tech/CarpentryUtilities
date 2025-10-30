def parseFrac(frac: str) -> float:
    fracClean = frac.strip()
    parts = fracClean.split("/")
    decimal = int(parts[0]) / int(parts[1])
    decimal = float(decimal)
    return decimal

def parseLen(term: str) -> float:
    term = term.strip()

    feet = 0
    whole = 0
    frac = 0
    inches = ''

    if (not "'" in term):
        inches = term
    elif(not "\"" in term):
        feet = float(term.strip("' "))
    else:
        feet, inches = term.split("'")
        feet = float(feet.strip())

    if ("\"" in term):
        inches = inches.strip("\" ")
        if (" " in inches):
            whole, fracStr = inches.split(" ", 1)
            whole = float(whole.strip())
            frac = parseFrac(fracStr)
        elif ("/" in inches):
            frac = parseFrac(inches)
        else:
            whole = float(inches)
    
    totalLen = feet * 12.0 + whole + frac

    return totalLen


