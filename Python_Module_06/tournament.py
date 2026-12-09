import ex3
import ex4

def main() -> None:
    flamefactory = ex3.FlameFactory()
    transformfactory = ex3.TransformCreatureFactory()
    normalstrategy = ex4.NormalStrategy()
    aggresivestrategy = ex4.AggressiveStrategy()
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggresive) ]")
    flameling = flamefactory.create_base()
    shiftling = transformfactory.create_base()
    print("*** Tournament ***")
    print("2 opponents involved")
    print("\n* Battle *")
    print(flameling.describe())
    print(" vs.")
    print(shiftling.describe())
    print(" now fight!")
    normalstrategy.act(flameling)
    aggresivestrategy.act(shiftling)

    print("\nTournament 1 (error)")
    print(" [ (Shiftling+Aggresive), (Flameling+Aggresive) ]")   
    print("*** Tournament ***")
    print("2 opponents involved")
    print("\n* Battle *")
    print(shiftling.describe())
    print(" vs.")
    print(flameling.describe())
    print(" now fight!")
    try:
        aggresivestrategy.act(shiftling)
        aggresivestrategy.act(flameling)
    except ex4.InvalidStrategy as e:
        print(f"Battle error, aborting tournament: {e}")

    
    

if __name__ == "__main__":
    main()