class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1
        else:
            raise ValueError(f"Unknown player: {player_name}")

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self.even_score()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            return self.advantage_score()
        else:
            return self.normal_score()

    def even_score(self):
        if self.player1_score == 0:
            return "Love-All"
        elif self.player1_score == 1:
            return "Fifteen-All"
        elif self.player1_score == 2:
            return "Thirty-All"
        else:
            return "Deuce"

    def advantage_score(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return f"Advantage {self.player1_name}"
        elif score_difference == -1:
            return f"Advantage {self.player2_name}"
        elif score_difference >= 2:
            return f"Win for {self.player1_name}"
        else:
            return f"Win for {self.player2_name}"

    def normal_score(self):
        point_names = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty"}

        score = ""

        for i, temp_score in enumerate((self.player1_score, self.player2_score)):
            if i == 1:
                score += "-"

            score += point_names[temp_score]

        return score