import random
import json
import os
from datetime import datetime

CHOICES = ["rock", "paper", "scissors"]
ALIASES = {"r": "rock", "p": "paper", "s": "scissors"}
DATA_FILE = "stats_rps.json"

def load_stats():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "total_games": 0,
        "wins": 0,
        "losses": 0,
        "ties": 0,
        "current_streak": 0,
        "best_win_streak": 0,
        "last_played": None
    }

def save_stats(stats):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(stats, f, indent=2)
    except Exception:
        pass

def instructions():
    print("=" * 56)
    print("          ✊✋✌️  ROCK–PAPER–SCISSORS")
    print("=" * 56)
    print("Rules: Rock crushes Scissors, Scissors cut Paper, Paper covers Rock.")
    print("How to play: type 'rock', 'paper', or 'scissors' (or 'r'/'p'/'s').")
    print("I'll play against you. We'll see who wins each match!")
    print("-" * 56)

def normalize_choice(inp):
    x = inp.strip().lower()
    if x in ALIASES:
        return ALIASES[x]
    return x

def get_player_choice():
    while True:
        raw = input("Your move (rock/paper/scissors or r/p/s): ")
        choice = normalize_choice(raw)
        if choice in CHOICES:
            return choice
        print("⚠️ Invalid choice. Please type rock, paper, or scissors (or r/p/s)." )

def decide_winner(player, computer):
    if player == computer:
        return "tie"
    wins = (player == "rock" and computer == "scissors") or \           (player == "scissors" and computer == "paper") or \           (player == "paper" and computer == "rock")
    return "win" if wins else "loss"

def emoji_for(choice):
    return {"rock": "✊", "paper": "✋", "scissors": "✌️"}[choice]

def play_match():
    player = get_player_choice()
    comp = random.choice(CHOICES)
    result = decide_winner(player, comp)

    print(f"You: {player.capitalize()} {emoji_for(player)}  vs  Computer: {comp.capitalize()} {emoji_for(comp)}")
    if result == "win":
        print("🎉 You win this match!")
    elif result == "loss":
        print("😅 You lose this match.")
    else:
        print("🤝 It's a tie.")
    return result

def main():
    stats = load_stats()
    instructions()

    while True:
        result = play_match()

        stats["total_games"] += 1
        if result == "win":
            stats["wins"] += 1
            stats["current_streak"] += 1
            if stats["current_streak"] > stats["best_win_streak"]:
                stats["best_win_streak"] = stats["current_streak"]
                print(f"🏆 New best win streak: {stats['best_win_streak']}")
        elif result == "loss":
            stats["losses"] += 1
            stats["current_streak"] = 0
        else:
            stats["ties"] += 1

        stats["last_played"] = datetime.now().isoformat(timespec="seconds")
        save_stats(stats)

        print("-" * 56)
        print("Session Stats:  Games: {g} | Wins: {w} | Losses: {l} | Ties: {t} | Best Streak: {b}".format(
            g=stats["total_games"], w=stats["wins"], l=stats["losses"], t=stats["ties"], b=stats["best_win_streak"]
        ))
        print("-" * 56)

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! See you next time 👋")
            break

if __name__ == "__main__":
    main()
