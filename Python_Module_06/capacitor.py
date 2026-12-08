import ex3


def main() -> None:
    print("Testing Creature with transform capability")
    print(" base:")
    transformfactory = ex3.TransformCreatureFactory()
    shiftling = transformfactory.create_base()
    print(shiftling.describe())
    print(shiftling.attack())
    print(shiftling.transform())
    print(shiftling.attack())
    print(shiftling.revert())
    print(" envolved:")
    morphagon = transformfactory.create_evolved()
    print(morphagon.describe())
    print(morphagon.attack())
    print(morphagon.transform())
    print(morphagon.attack())
    print(morphagon.revert())
        

if __name__ == "__main__":
    main()