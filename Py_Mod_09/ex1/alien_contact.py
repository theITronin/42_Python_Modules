from datetime import datetime
from enum import Enum
try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError as e:
    print(f"Package not found: {e}")
    print("Install pydantic:\npip install 'Pydantic~=2.0'")


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def aliencontact_validator(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if (self.contact_type is ContactType.PHYSICAL
                and self.is_verified is False):
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type is ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if (self.signal_strength > 7.0 and not self.message_received):
            raise ValueError("Strong signals (> 7.0) "
                             "should include received messages")
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    aliencontact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime(2026, 12, 10),
        location="Area 51, Nevada",
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli"
        )
    print("Valid contact report:")
    print(f"ID: {aliencontact.contact_id}")
    print(f"Type: {aliencontact.contact_type.value}")
    print(f"Location: {aliencontact.location}")
    print(f"Signal: {aliencontact.signal_strength}/10")
    print(f"Duration: {aliencontact.duration_minutes} minutes")
    print(f"Witnesses: {aliencontact.witness_count}")
    print(f"Message: '{aliencontact.message_received}'")
    print("\n======================================")
    print("Expected validation error:")
    try:
        aliencontact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2026, 12, 10),
            location="Area 51, Nevada",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received="Greetings from Zeta Reticuli"
            )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
