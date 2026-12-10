
class Match:
    """Class for managing one league match."""

    def __init__(self, match_id, home_team, away_team):
        if not match_id:
            raise ValueError("Match ID cannot be empty.")

        if not home_team.strip() or not away_team.strip():
            raise ValueError("Team names cannot be empty.")

        if home_team.lower() == away_team.lower():
            raise ValueError("A team cannot play against itself.")

        self.match_id = match_id
        self.home_team = home_team
        self.away_team = away_team

        self.__home_score = 0
        self.__away_score = 0
        self.__played = False

    def set_result(self, home_score, away_score):
        if type(home_score) != int or type(away_score) != int:
            raise ValueError("Scores must be whole numbers.")

        if home_score < 0 or away_score < 0:
            raise ValueError("Scores cannot be negative.")

        self.__home_score = home_score
        self.__away_score = away_score
        self.__played = True

    def get_home_score(self):
        return self.__home_score

    def get_away_score(self):
        return self.__away_score

    def is_played(self):
        return self.__played

    def __str__(self):
        if self.__played:
            return (self.home_team + " " +
                    str(self.__home_score) + " - " +
                    str(self.__away_score) + " " +
                    self.away_team)

        return self.home_team + " vs " + self.away_team
