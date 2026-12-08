import ex3

def main() -> None:
    print("Testing factory")
    flamefactory = ex3.FlameFactory()
    flameling = flamefactory.create_base()
    print(flameling.describe())
    print(flameling.attack())
    pyrodon = flamefactory.create_evolved()
    print(pyrodon.describe())
    print(pyrodon.attack())

    print("\nTesting factory")
    transformfactory = ex3.TransformCreatureFactory()
    shiftling = transformfactory.create_base()
    print(shiftling.describe())
    print(shiftling.attack())
    morphagon = transformfactory.create_evolved()
    print(morphagon.describe())
    print(morphagon.attack())
    
    print("\nTesting battle")
    print(flameling.describe())
    print(" vs.")
    print(shiftling.describe())
    print(" fight!")
    print(flameling.attack())
    print(shiftling.attack())


if __name__ == "__main__":
    main()