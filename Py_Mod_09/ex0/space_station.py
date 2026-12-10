from datetime import datetime
try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError as e:
    print(f"Package not found: {e}")
    print("Install pydantic:\npip install 'Pydantic~=2.0'")


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    spacestation = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2026, 12, 10)
        )
    print("Valid station created:")
    print(f"ID: {spacestation.station_id}")
    print(f"Name: {spacestation.name}")
    print(f"Crew: {spacestation.crew_size} people")
    print(f"Power: {spacestation.power_level}%")
    print(f"Oxygen: {spacestation.oxygen_level}%")
    if spacestation.is_operational:
        print("Status: Operational")
    else:
        print("Status: No operational")
    print("\n========================================")
    print("Expected validation error:")
    try:
        spacestation = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=30,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 12, 10)
            )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
