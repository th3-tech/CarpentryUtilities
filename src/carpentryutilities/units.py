from . import parse
from math import gcd, modf

# All strictly for IO, return strings, and may not preserve precision

def feetToInches(lenFt: int | float) -> str:
    return f"{lenFt * 12:g}\""

def inchesToFeet(lenIn: int | float) -> str:
    return f"{lenIn / 12:g}'"

def numToFrac(num: int | float, precision: int = 16) -> str:
    frac = [round(num * precision), precision]
    denom = gcd(frac[0], frac[1])

    frac[0] //= denom
    frac[1] //= denom
    return str(frac[0]) + "/" + str(frac[1])

def numToMixedNum(num: int | float, precision: int = 16) -> str:
    decimal, whole = modf(num)
    if (round(decimal * precision) == 0):
        frac = ''
    elif (round(decimal * precision) == precision):
        frac = ''
        whole += 1
    else:
        frac = numToFrac(decimal, precision)

    wholeStr = "" if (whole == 0) else str(int(whole))
    spacing = "" if (whole == 0 or frac == '') else " "
    # fracStr = "" if (frac[0] == '0') else frac
    return wholeStr + spacing + frac

def inchesToMixedMeasurment(lenIn: int | float, precision: int = 16) -> str:
    feet = str(int(lenIn // 12)) + "'" if (lenIn >= 12) else ""
    inches = numToMixedNum(lenIn % 12, precision)
    spacing = "" if (feet == '' or inches == '') else " "
    inches = "" if (inches == "") else spacing + inches + "\""
    return feet + inches

# returns a length in decimal inches, for ease
def length(len, type = "in") -> float:
    if (isinstance(len, str)):
        return parse.parseLen(len)
    
    if (type == 'ft'):
        return len * 12.0
    elif (type == "mm"):
        return len / 25.4
    elif (type == "cm"):
        return len / 2.54
    elif (type == "m"):
        return len * 39.36
    else:
        return len * 1.0