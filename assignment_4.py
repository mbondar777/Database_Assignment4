import matplotlib.pyplot as plt

genres = ["Indie", "Action", "Casual", "Adventure", "Simulation", "Strategy", "RPG", "Free To Play", "Early Access", "Sports"]
counts = [4399, 2793, 2620, 2516, 1570, 1539, 1510, 710, 473, 254]
plt.figure(figsize=(12, 7))
bars = plt.barh(genres, counts)
plt.xlabel('Number of Games')
plt.title('Top 10 Steam Game Genres by Count')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()