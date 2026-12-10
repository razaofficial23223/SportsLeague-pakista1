
class Entity:
    """Base class for a league entity."""

    def __init__(self, name, entity_id):
        if not name.strip():
            raise ValueError("Team name cannot be empty.")
        self.name = name
        self.entity_id = entity_id


class RankMixin:
    def rank_message(self, rank):
        return "Team Rank: " + str(rank)


class Team(Entity, RankMixin):
    total_teams = 0

    def __init__(self, name, entity_id):
        super().__init__(name, entity_id)
        self.__played = 0
        self.__won = 0
        self.__drawn = 0
        self.__lost = 0
        self.__goals_for = 0
        self.__goals_against = 0
        self.__points = 0
        Team.total_teams += 1

    def get_played(self):
        return self.__played

    def get_won(self):
        return self.__won

    def get_drawn(self):
        return self.__drawn

    def get_lost(self):
        return self.__lost

    def get_goals_for(self):
        return self.__goals_for

    def get_goals_against(self):
        return self.__goals_against

    def get_points(self):
        return self.__points

    def get_goal_difference(self):
        return self.__goals_for - self.__goals_against

    def add_result(self, goals_for, goals_against, points):
        self.__played += 1
        self.__goals_for += goals_for
        self.__goals_against += goals_against
        self.__points += points

        if goals_for > goals_against:
            self.__won += 1
        elif goals_for == goals_against:
            self.__drawn += 1
        else:
            self.__lost += 1

    def reset_stats(self):
        self.__played = 0
        self.__won = 0
        self.__drawn = 0
        self.__lost = 0
        self.__goals_for = 0
        self.__goals_against = 0
        self.__points = 0

    def load_stats(self, played, won, drawn, lost,
                   goals_for, goals_against, points):
        self.__played = played
        self.__won = won
        self.__drawn = drawn
        self.__lost = lost
        self.__goals_for = goals_for
        self.__goals_against = goals_against
        self.__points = points

    def get_data(self):
        return {
            "name": self.name,
            "entity_id": self.entity_id
        }

    def __str__(self):
        return (self.name + " | Played: " +
                str(self.__played) + " | Points: " +
                str(self.__points))

    def __lt__(self, other):
        if self.__points != other.get_points():
            return self.__points < other.get_points()
        if self.get_goal_difference() != other.get_goal_difference():
            return self.get_goal_difference() < other.get_goal_difference()
        return self.__goals_for < other.get_goals_for()
