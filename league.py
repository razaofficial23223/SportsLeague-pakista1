
from team import Team
from match import Match
from scoring import FootballScoring


class League:
    """Class for managing sports league."""

    def __init__(self):
        self.teams = []
        self.matches = []
        self.scoring_policy = FootballScoring()

    def add_team(self, name):
        if not name.strip():
            raise ValueError("Team name cannot be empty.")

        if self.find_team(name):
            raise ValueError("Team already exists.")

        entity_id = "T" + str(len(self.teams) + 1).zfill(2)

        team = Team(name, entity_id)
        self.teams.append(team)

        return team

    def find_team(self, name):
        for team in self.teams:
            if team.name.lower() == name.lower():
                return team
        return None

    def set_scoring(self, policy):
        self.scoring_policy = policy

    def generate_fixtures(self):
        if len(self.teams) < 2:
            raise ValueError("At least 2 teams are required.")

        count = 0

        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):

                home = self.teams[i].name
                away = self.teams[j].name

                exists = False

                for match in self.matches:
                    if (match.home_team == home and
                            match.away_team == away) or (
                            match.home_team == away and
                            match.away_team == home):
                        exists = True
                        break

                if not exists:
                    match_id = "M" + str(len(self.matches) + 1).zfill(2)

                    new_match = Match(match_id, home, away)
                    self.matches.append(new_match)
                    count += 1

        return count

    def record_result(self, match_id, home_score, away_score):
        selected_match = None

        for match in self.matches:
            if match.match_id == match_id:
                selected_match = match
                break

        if selected_match is None:
            raise ValueError("Match not found.")

        if selected_match.is_played():
            raise ValueError("Result already recorded.")

        selected_match.set_result(home_score, away_score)

        self.recalculate_standings()

    def recalculate_standings(self):
        for team in self.teams:
            team.reset_stats()

        for match in self.matches:
            if match.is_played():

                home = self.find_team(match.home_team)
                away = self.find_team(match.away_team)

                home_score = match.get_home_score()
                away_score = match.get_away_score()

                home_points = self.scoring_policy.points_for(
                    home_score, away_score
                )

                away_points = self.scoring_policy.points_for(
                    away_score, home_score
                )

                home.add_result(home_score, away_score, home_points)
                away.add_result(away_score, home_score, away_points)

    def get_standings(self):
        standings = self.teams.copy()
        standings.sort(reverse=True)
        return standings
