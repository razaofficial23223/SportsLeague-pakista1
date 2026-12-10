
class ScoringPolicy:
    """Base scoring policy."""

    def points_for(self, goals_for, goals_against):
        return 0


class FootballScoring(ScoringPolicy):
    """Football scoring system."""

    def points_for(self, goals_for, goals_against):
        if goals_for > goals_against:
            return 3
        elif goals_for == goals_against:
            return 1
        else:
            return 0


class CricketScoring(ScoringPolicy):
    """Cricket scoring system."""

    def points_for(self, goals_for, goals_against):
        if goals_for > goals_against:
            return 2
        elif goals_for == goals_against:
            return 1
        else:
            return 0
