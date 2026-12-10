
import tkinter as tk
from tkinter import messagebox
from league import League
from scoring import FootballScoring, CricketScoring
from storage import Storage


class SportsLeagueApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Sports League Management System")
        self.root.geometry("700x600")

        self.league = League()
        self.storage = Storage()

        self.create_window()

    def create_window(self):
        tk.Label(
            self.root,
            text="SPORTS LEAGUE MANAGEMENT SYSTEM",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        tk.Label(self.root, text="Team Name").pack()

        self.team_entry = tk.Entry(self.root, width=30)
        self.team_entry.pack(pady=5)

        tk.Button(
            self.root, text="Add Team",
            command=self.add_team
        ).pack(pady=5)

        tk.Button(
            self.root, text="View Teams",
            command=self.view_teams
        ).pack(pady=5)

        tk.Label(self.root, text="Select Sport").pack(pady=5)

        self.sport = tk.StringVar(value="Football")

        tk.OptionMenu(
            self.root, self.sport,
            "Football", "Cricket"
        ).pack()

        tk.Button(
            self.root, text="Generate Fixtures",
            command=self.generate_fixtures
        ).pack(pady=5)

        tk.Button(
            self.root, text="View Fixtures",
            command=self.view_fixtures
        ).pack(pady=5)

        tk.Label(self.root, text="Match ID").pack()

        self.match_entry = tk.Entry(self.root, width=20)
        self.match_entry.pack()

        tk.Label(self.root, text="Home Score").pack()

        self.home_score = tk.Entry(self.root, width=20)
        self.home_score.pack()

        tk.Label(self.root, text="Away Score").pack()

        self.away_score = tk.Entry(self.root, width=20)
        self.away_score.pack()

        tk.Button(
            self.root, text="Record Result",
            command=self.record_result
        ).pack(pady=5)

        tk.Button(
            self.root, text="View Standings",
            command=self.view_standings
        ).pack(pady=5)

        tk.Button(
            self.root, text="Save Teams",
            command=self.save_teams
        ).pack(pady=5)

        self.output = tk.Listbox(self.root, width=75, height=10)
        self.output.pack(pady=15)

    def add_team(self):
        try:
            name = self.team_entry.get()
            self.league.add_team(name)
            messagebox.showinfo("Success", "Team Added Successfully!")
            self.team_entry.delete(0, tk.END)
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def view_teams(self):
        self.output.delete(0, tk.END)
        for team in self.league.teams:
            self.output.insert(tk.END, str(team))

    def generate_fixtures(self):
        try:
            if self.sport.get() == "Football":
                self.league.set_scoring(FootballScoring())
            else:
                self.league.set_scoring(CricketScoring())

            count = self.league.generate_fixtures()
            messagebox.showinfo(
                "Success",
                str(count) + " Fixtures Generated!"
            )
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def view_fixtures(self):
        self.output.delete(0, tk.END)
        for match in self.league.matches:
            self.output.insert(tk.END, match.match_id + " | " + str(match))

    def record_result(self):
        try:
            match_id = self.match_entry.get().strip()
            home = int(self.home_score.get())
            away = int(self.away_score.get())

            self.league.record_result(match_id, home, away)

            messagebox.showinfo("Success", "Result Recorded!")

            self.match_entry.delete(0, tk.END)
            self.home_score.delete(0, tk.END)
            self.away_score.delete(0, tk.END)

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def view_standings(self):
        self.output.delete(0, tk.END)
        rank = 1

        for team in self.league.get_standings():
            self.output.insert(
                tk.END,
                str(rank) + ". " + team.name +
                " | Played: " + str(team.get_played()) +
                " | Points: " + str(team.get_points()) +
                " | GD: " + str(team.get_goal_difference())
            )
            rank += 1

    def save_teams(self):
        try:
            self.storage.save_teams(
                self.league.teams,
                "/kaggle/working/SportsLeague/teams.txt"
            )
            messagebox.showinfo("Success", "Teams Saved Successfully!")
        except Exception as error:
            messagebox.showerror("Error", str(error))
