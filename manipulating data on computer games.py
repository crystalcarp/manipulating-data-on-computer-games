data = [
    ("Alex", "Minecraft", 54),
    ("Ben", "Fortnite", 88),
    ("Chloe", "FIFA", 42),
    ("Dylan", "Minecraft", 71),
    ("Ella", "FIFA", 95)
]

print("All Player Scores:")
for player, game, score in data:
    print(f"Player: {player}, Game: {game}, Score: {score}")

game_to_view = input("\nEnter the game you want to view (e.g., FIFA): ")


players_for_game = [(player, score) for player, game, score in data if game.lower() == game_to_view.lower()]

if players_for_game:
    print(f"\nPlayers who play {game_to_view}:")
    for player, score in players_for_game:
        print(f"- {player} with score {score}")
    
    highest_score = max(score for _, score in players_for_game)
    print(f"\nHighest score for {game_to_view}: {highest_score}")
else:
    print(f"\nNo players found for the game '{game_to_view}'.")

print("\nThanks for checking the leaderboard!")
