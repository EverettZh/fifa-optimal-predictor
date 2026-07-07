import unittest

from step1_game_state import GameState, Goalkeeper, Player, create_example_game_state


class TestGameState(unittest.TestCase):
    def test_example_game_state_is_valid(self) -> None:
        state = create_example_game_state()

        self.assertEqual(state.ball_holder.name, "CAM")
        self.assertEqual(len(state.attackers), 3)
        self.assertEqual(len(state.defenders), 3)
        self.assertEqual(state.goalkeeper.name, "GK")
        self.assertEqual(state.attacking_goal, "right")
        self.assertIn(state.ball_holder, state.attackers)

    def test_invalid_x_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Player("BadX", "Attack", 110, 30, 80, 80, 80, 80, 40)

    def test_invalid_y_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Player("BadY", "Attack", 60, 70, 80, 80, 80, 80, 40)

    def test_invalid_rating_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Player("BadRating", "Attack", 60, 30, 101, 80, 80, 80, 40)

    def test_invalid_goalkeeper_rating_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Goalkeeper("BadGK", "Defense", 100, 34, 101, 84, 78, 89, 85)

    def test_ball_holder_must_be_attacker(self) -> None:
        attacker = Player("CAM", "Attack", 62, 34, 78, 86, 88, 79, 45)
        other_attacker = Player("ST", "Attack", 78, 34, 85, 82, 74, 87, 38)
        defender = Player("CB1", "Defense", 82, 30, 70, 58, 65, 40, 86)
        goalkeeper = Goalkeeper("GK", "Defense", 102, 34, 87, 84, 78, 89, 85)
        outsider = Player("RW", "Attack", 74, 18, 92, 89, 80, 81, 35)

        with self.assertRaises(ValueError):
            GameState(
                attackers=[attacker, other_attacker],
                defenders=[defender],
                goalkeeper=goalkeeper,
                ball_holder=outsider,
                attacking_goal="right",
            )

    def test_attacking_goal_must_be_left_or_right(self) -> None:
        attacker = Player("CAM", "Attack", 62, 34, 78, 86, 88, 79, 45)
        teammate = Player("ST", "Attack", 78, 34, 85, 82, 74, 87, 38)
        defender = Player("CB1", "Defense", 82, 30, 70, 58, 65, 40, 86)
        goalkeeper = Goalkeeper("GK", "Defense", 102, 34, 87, 84, 78, 89, 85)

        with self.assertRaises(ValueError):
            GameState(
                attackers=[attacker, teammate],
                defenders=[defender],
                goalkeeper=goalkeeper,
                ball_holder=attacker,
                attacking_goal="upfield",
            )


if __name__ == "__main__":
    unittest.main()
