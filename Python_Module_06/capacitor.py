import ex3
from ex3.capability import TransformCapability


def main() -> None:
    print("Testing Creature with transform capability")
    print(" base:")
    transformfactory = ex3.TransformCreatureFactory()
    shiftling = transformfactory.create_base()
    print(shiftling.describe())
    print(shiftling.attack())
    if isinstance(shiftling, TransformCapability):
        print(shiftling.transform())
        print(shiftling.attack())
        (shiftling.revert())
        print(" envolved:")
    morphagon = transformfactory.create_evolved()
    print(morphagon.describe())
    print(morphagon.attack())
    if isinstance(morphagon, TransformCapability):
        print(morphagon.transform())
        print(morphagon.attack())
        print(morphagon.revert())


if __name__ == "__main__":
    main()
