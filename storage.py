
import os
from team import Team
from match import Match

class Storage:

    def save_teams(self, teams, filename="teams.txt"):
        temp_file = filename + ".tmp"

        with open(temp_file, "w") as file:
            for team in teams:
                data = [
                    team.entity_id,
                    team.name,
                    str(team.get_played()),
                    str(team.get_won()),
                    str(team.get_drawn()),
                    str(team.get_lost()),
                    str(team.get_goals_for()),
                    str(team.get_goals_against()),
                    str(team.get_points())
                ]
                file.write("|".join(data) + "\n")

        os.replace(temp_file, filename)

    def load_teams(self, filename="teams.txt"):
        teams = []

        if not os.path.exists(filename):
            return teams

        with open(filename, "r") as file:
            for line_number, line in enumerate(file, start=1):
                try:
                    data = line.strip().split("|")

                    if len(data) != 9:
                        raise ValueError()

                    team = Team(data[1], data[0])

                    played, won, drawn, lost, gf, ga, points = map(int, data[2:])

                    if min(played, won, drawn, lost, gf, ga, points) < 0:
                        raise ValueError()

                    team.load_stats(played, won, drawn, lost, gf, ga, points)
                    teams.append(team)

                except:
                    raise ValueError("Invalid team data at row " + str(line_number))

        return teams
