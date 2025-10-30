import carpentryutilities as cu
# l = cu.len

def main():
    print(cu.units.feetToInches(12))
    print(cu.parse.parseFrac("3/8"))
    print(cu.parse.parseLen(''' 3 5/16" '''))
    print(cu.parse.parseLen(''' 3' 4 9/16" '''))
    print(cu.parse.parseLen(''' 3.5" '''))
    print(cu.parse.parseLen(''' 3.5' '''))
    print(cu.parse.parseLen(''' 3.5' 3.4 1/2" '''))

    print(cu.units.numToMixedNum(1.6876, 16))

    assert(cu.units.length(3, "ft") == 36) 

    print(cu.units.length(39.125))
    print(cu.units.length(''' 3' 3 1/8" '''))
    print(cu.units.length(''' 3.26041666667' '''))

    cu.pitmm(cu.len(5.5125, 'ft'))

    assert(cu.itmm(190.5) == '15\' 10 1/2"') 





if __name__ == "__main__":
    main()