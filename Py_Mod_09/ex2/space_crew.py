from datetime import datetime
from enum import Enum
try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError as e:
    print(f"Package not found: {e}")
    print("Install pydantic:\npip install 'Pydantic~=2.0'")


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., ge=1, le=3650)
    crew: list[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validator(self) -> "SpaceMission":
        if not (self.mission_id.startswith("M")):
            raise ValueError("Mission ID must start with 'M'")
        isleader = any(member.rank in (Rank.COMMANDER, Rank.CAPTAIN)
                       for member in self.crew)
        if not isleader:
            raise ValueError("Mission must have at least one "
                             "Commander or Captain")
        if (self.duration_days > 365
            and (len([member for member in self.crew
                      if member.years_experience > 5])
                 < len(self.crew) / 2)):
            raise ValueError("Long missions (> 365 days) need 50% experienced "
                             "crew (5+ years)")
        check_inactive = any(member.is_active is False for member in self.crew)
        if check_inactive:
            raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    sarah = CrewMember(
        member_id="CM1",
        name="Shara Connor",
        rank=Rank.COMMANDER,
        age=30,
        specialization="Mission Command",
        years_experience=10
        )
    john = CrewMember(
        member_id="CM2",
        name="John Smith",
        rank=Rank.LIEUTENANT,
        age=30,
        specialization="Navigation",
        years_experience=10
        )
    alice = CrewMember(
        member_id="CM3",
        name="Alice Johnson",
        rank=Rank.OFFICER,
        age=30,
        specialization="Engineering",
        years_experience=10
        )
    list_members: list[CrewMember] = [sarah, john, alice]
    spacemission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime(2026, 12, 10),
        duration_days=900,
        crew=list_members,
        budget_millions=2500.0
    )
    print(f"Mission: {spacemission.mission_name}")
    print(f"ID: {spacemission.mission_id}")
    print(f"Destination: {spacemission.destination}")
    print(f"Budget: ${spacemission.budget_millions}M")
    print(f"Crew size: {len(spacemission.crew)}")
    print("Crew members:")
    for member in spacemission.crew:
        print(f"- {member.name} ({member.rank.value}) "
              f"- {member.specialization}")
    print("\n=========================================")
    print("Expected validation error:")
    list_members2: list[CrewMember] = [john, alice]
    try:
        spacemission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime(2026, 12, 10),
            duration_days=900,
            crew=list_members2,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
