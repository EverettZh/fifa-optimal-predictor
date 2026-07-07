from pathlib import Path

from step1_game_state import (
    PITCH_LENGTH,
    PITCH_WIDTH,
    GameState,
    Goalkeeper,
    Player,
    create_example_game_state,
)


SVG_SCALE = 10
MARGIN = 40
PLAYER_RADIUS = 12
OUTPUT_FILE = Path("step2_game_state.svg")
PENALTY_BOX_LENGTH = 16.5
PENALTY_BOX_WIDTH = 40.3
SIX_YARD_BOX_LENGTH = 5.5
SIX_YARD_BOX_WIDTH = 18.32
GOAL_DEPTH = 2.44
GOAL_WIDTH = 7.32


def pitch_to_svg(x: float, y: float) -> tuple[float, float]:
    """Convert pitch coordinates into SVG canvas coordinates."""
    svg_x = MARGIN + (x * SVG_SCALE)
    svg_y = MARGIN + (y * SVG_SCALE)
    return svg_x, svg_y


def draw_pitch() -> list[str]:
    """Return the basic football pitch SVG elements."""
    width = PITCH_LENGTH * SVG_SCALE
    height = PITCH_WIDTH * SVG_SCALE
    center_x = MARGIN + (width / 2)
    center_y = MARGIN + (height / 2)
    penalty_box_y = (PITCH_WIDTH - PENALTY_BOX_WIDTH) / 2
    six_yard_box_y = (PITCH_WIDTH - SIX_YARD_BOX_WIDTH) / 2
    goal_y = (PITCH_WIDTH - GOAL_WIDTH) / 2

    left_penalty_x, left_penalty_y = pitch_to_svg(0, penalty_box_y)
    right_penalty_x, right_penalty_y = pitch_to_svg(
        PITCH_LENGTH - PENALTY_BOX_LENGTH, penalty_box_y
    )
    left_six_x, left_six_y = pitch_to_svg(0, six_yard_box_y)
    right_six_x, right_six_y = pitch_to_svg(
        PITCH_LENGTH - SIX_YARD_BOX_LENGTH, six_yard_box_y
    )
    left_goal_x, left_goal_y = pitch_to_svg(-GOAL_DEPTH, goal_y)
    right_goal_x, right_goal_y = pitch_to_svg(PITCH_LENGTH, goal_y)

    return [
        f'<rect x="{MARGIN}" y="{MARGIN}" width="{width}" height="{height}" '
        'fill="#2e8b57" stroke="white" stroke-width="3" />',
        f'<line x1="{center_x}" y1="{MARGIN}" x2="{center_x}" '
        f'y2="{MARGIN + height}" stroke="white" stroke-width="3" />',
        f'<circle cx="{center_x}" cy="{center_y}" r="70" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<circle cx="{center_x}" cy="{center_y}" r="3" fill="white" />',
        f'<rect x="{left_penalty_x}" y="{left_penalty_y}" '
        f'width="{PENALTY_BOX_LENGTH * SVG_SCALE}" '
        f'height="{PENALTY_BOX_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<rect x="{right_penalty_x}" y="{right_penalty_y}" '
        f'width="{PENALTY_BOX_LENGTH * SVG_SCALE}" '
        f'height="{PENALTY_BOX_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<rect x="{left_six_x}" y="{left_six_y}" '
        f'width="{SIX_YARD_BOX_LENGTH * SVG_SCALE}" '
        f'height="{SIX_YARD_BOX_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<rect x="{right_six_x}" y="{right_six_y}" '
        f'width="{SIX_YARD_BOX_LENGTH * SVG_SCALE}" '
        f'height="{SIX_YARD_BOX_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<rect x="{left_goal_x}" y="{left_goal_y}" '
        f'width="{GOAL_DEPTH * SVG_SCALE}" height="{GOAL_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
        f'<rect x="{right_goal_x}" y="{right_goal_y}" '
        f'width="{GOAL_DEPTH * SVG_SCALE}" height="{GOAL_WIDTH * SVG_SCALE}" '
        'fill="none" stroke="white" stroke-width="3" />',
    ]


def draw_player(player: Player | Goalkeeper, color: str, outline: str = "white") -> str:
    """Draw one player as a circle plus a short label."""
    svg_x, svg_y = pitch_to_svg(player.x, player.y)

    return (
        f'<circle cx="{svg_x}" cy="{svg_y}" r="{PLAYER_RADIUS}" '
        f'fill="{color}" stroke="{outline}" stroke-width="2" />'
        f'<text x="{svg_x}" y="{svg_y - 18}" text-anchor="middle" '
        'font-family="Arial, sans-serif" font-size="14" fill="white">'
        f"{player.name}</text>"
    )


def build_svg(game_state: GameState) -> str:
    """Build the complete SVG markup for the current game state."""
    canvas_width = (PITCH_LENGTH * SVG_SCALE) + (MARGIN * 2)
    canvas_height = (PITCH_WIDTH * SVG_SCALE) + (MARGIN * 2)

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_width}" '
        f'height="{canvas_height}" viewBox="0 0 {canvas_width} {canvas_height}">',
        '<rect width="100%" height="100%" fill="#1f5f3a" />',
        *draw_pitch(),
    ]

    for attacker in game_state.attackers:
        if attacker == game_state.ball_holder:
            svg_parts.append(draw_player(attacker, color="#ffd700", outline="black"))
        else:
            svg_parts.append(draw_player(attacker, color="#1e90ff"))

    for defender in game_state.defenders:
        svg_parts.append(draw_player(defender, color="#dc143c"))

    svg_parts.append(draw_player(game_state.goalkeeper, color="#ff8c00"))
    svg_parts.append("</svg>")
    return "\n".join(svg_parts)


def save_svg(game_state: GameState, output_file: Path = OUTPUT_FILE) -> Path:
    """Create the SVG file for the example game state."""
    svg_content = build_svg(game_state)
    output_file.write_text(svg_content, encoding="utf-8")
    return output_file


def main() -> None:
    """Generate a simple pitch image showing the current players."""
    game_state = create_example_game_state()
    output_path = save_svg(game_state)

    print("Step 2 visualization created successfully.")
    print(f"Output file: {output_path}")
    print("Attackers are blue, defenders are red, the goalkeeper is orange, and the ball holder is gold.")


if __name__ == "__main__":
    main()
