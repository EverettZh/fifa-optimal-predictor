from dataclasses import dataclass


PITCH_LENGTH = 105
PITCH_WIDTH = 68
MIN_RATING = 0
MAX_RATING = 100
VALID_ATTACKING_GOALS = {"left", "right"}


def validate_pitch_coordinates(name: str, x: float, y: float) -> None:
    """Check that a player is placed inside the football pitch."""
    if not 0 <= x <= PITCH_LENGTH:
        raise ValueError(
            f"{name}: x-coordinate must be between 0 and {PITCH_LENGTH}."
        )

    if not 0 <= y <= PITCH_WIDTH:
        raise ValueError(
            f"{name}: y-coordinate must be between 0 and {PITCH_WIDTH}."
        )


def validate_ratings(name: str, ratings: dict[str, int]) -> None:
    """Check that every rating stays in the usual 0 to 100 range."""
    for rating_name, rating_value in ratings.items():
        if not MIN_RATING <= rating_value <= MAX_RATING:
            raise ValueError(
                f"{name}: {rating_name} must be between "
                f"{MIN_RATING} and {MAX_RATING}."
            )


@dataclass
class Player:
    """Represents one football player and their basic attributes."""

    name: str
    team: str
    x: float
    y: float
    pace: int
    dribbling: int
    passing: int
    shooting: int
    defending: int

    def __post_init__(self) -> None:
        """Validate pitch coordinates and player ratings after creation."""
        validate_pitch_coordinates(self.name, self.x, self.y)
        validate_ratings(
            self.name,
            {
                "pace": self.pace,
                "dribbling": self.dribbling,
                "passing": self.passing,
                "shooting": self.shooting,
                "defending": self.defending,
            },
        )


@dataclass
class Goalkeeper:
    """Represents a goalkeeper with goalkeeper-specific ratings."""

    name: str
    team: str
    x: float
    y: float
    diving: int
    handling: int
    kicking: int
    reflexes: int
    positioning: int

    def __post_init__(self) -> None:
        """Validate goalkeeper coordinates and goalkeeper ratings."""
        validate_pitch_coordinates(self.name, self.x, self.y)
        validate_ratings(
            self.name,
            {
                "diving": self.diving,
                "handling": self.handling,
                "kicking": self.kicking,
                "reflexes": self.reflexes,
                "positioning": self.positioning,
            },
        )


@dataclass
class GameState:
    """Stores the attackers, defenders, goalkeeper, and ball holder."""

    attackers: list[Player]
    defenders: list[Player]
    goalkeeper: Goalkeeper
    ball_holder: Player
    attacking_goal: str

    def __post_init__(self) -> None:
        """Ensure the core game-state relationships are valid."""
        if self.ball_holder not in self.attackers:
            raise ValueError("The ball holder must exist in the attackers list.")

        if self.attacking_goal not in VALID_ATTACKING_GOALS:
            raise ValueError("attacking_goal must be either 'left' or 'right'.")


def create_example_game_state() -> GameState:
    """Build a simple example attack with a goalkeeper and attack direction."""
    cam = Player(
        name="CAM",
        team="Attack",
        x=62,
        y=34,
        pace=78,
        dribbling=86,
        passing=88,
        shooting=79,
        defending=45,
    )

    striker = Player(
        name="ST",
        team="Attack",
        x=78,
        y=34,
        pace=85,
        dribbling=82,
        passing=74,
        shooting=87,
        defending=38,
    )

    right_winger = Player(
        name="RW",
        team="Attack",
        x=74,
        y=18,
        pace=92,
        dribbling=89,
        passing=80,
        shooting=81,
        defending=35,
    )

    defender_1 = Player(
        name="CB1",
        team="Defense",
        x=82,
        y=30,
        pace=70,
        dribbling=58,
        passing=65,
        shooting=40,
        defending=86,
    )

    defender_2 = Player(
        name="CB2",
        team="Defense",
        x=84,
        y=39,
        pace=72,
        dribbling=55,
        passing=63,
        shooting=42,
        defending=88,
    )

    defender_3 = Player(
        name="RB",
        team="Defense",
        x=79,
        y=21,
        pace=83,
        dribbling=60,
        passing=68,
        shooting=44,
        defending=80,
    )

    attackers = [cam, striker, right_winger]
    defenders = [defender_1, defender_2, defender_3]
    goalkeeper = Goalkeeper(
        name="GK",
        team="Defense",
        x=102,
        y=34,
        diving=87,
        handling=84,
        kicking=78,
        reflexes=89,
        positioning=85,
    )

    return GameState(
        attackers=attackers,
        defenders=defenders,
        goalkeeper=goalkeeper,
        ball_holder=cam,
        attacking_goal="right",
    )


def main() -> None:
    """Create and print the example game state."""
    game_state = create_example_game_state()

    print("Current ball holder:")
    print(
        f"- {game_state.ball_holder.name} at "
        f"({game_state.ball_holder.x}, {game_state.ball_holder.y})"
    )
    print(f"Attacking goal: {game_state.attacking_goal}")

    print("\nAttackers:")
    for attacker in game_state.attackers:
        print(
            f"- {attacker.name}: position=({attacker.x}, {attacker.y}), "
            f"pace={attacker.pace}, dribbling={attacker.dribbling}, "
            f"passing={attacker.passing}, shooting={attacker.shooting}"
        )

    print("\nDefenders:")
    for defender in game_state.defenders:
        print(
            f"- {defender.name}: position=({defender.x}, {defender.y}), "
            f"defending={defender.defending}"
        )

    print("\nGoalkeeper:")
    print(
        f"- {game_state.goalkeeper.name}: position="
        f"({game_state.goalkeeper.x}, {game_state.goalkeeper.y}), "
        f"diving={game_state.goalkeeper.diving}, "
        f"handling={game_state.goalkeeper.handling}, "
        f"reflexes={game_state.goalkeeper.reflexes}, "
        f"positioning={game_state.goalkeeper.positioning}"
    )


if __name__ == "__main__":
    main()
