import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/trends_analysed.csv")
threshold = 100 
df["is_popular"] = df["score"] >= threshold

#create outputs folder if not exists
if not os.path.exists("outputs"):
    os.makedirs("outputs")

#chart-1 top 10 stories by Score

top_stories = df.sort_values(by="score", ascending=False).head(10)
def shorten_title(title):
    if len(title) > 50:
        return title[:50] + "..."
    else:
        return title

top_stories["title"] = top_stories["title"].apply(shorten_title)

plt.figure(figsize=(10, 6))

plt.barh(top_stories["title"], top_stories["score"])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()

plt.savefig("outputs/chart1_top_stories.png")
plt.show()


#chart-2 stories per category

category_counts = df["category"].value_counts()

plt.figure(figsize=(10, 6))

plt.bar(category_counts.index, category_counts.values)
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")

plt.savefig("outputs/chart2_categories.png")
plt.show()


# Chart-3 score vs comments

plt.figure(figsize=(10, 6))

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7)
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7)

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()

plt.savefig("outputs/chart3_scatter.png")
plt.show()

# Bonus: dashboard

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# chart 1
axes[0].barh(top_stories["title"], top_stories["score"])
axes[0].set_title("Top Stories")
axes[0].invert_yaxis()

# chart 2
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Categories")

# chart 3
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7)
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7)
axes[2].set_title("Score vs Comments")
axes[2].legend()

plt.suptitle("TrendPulse Dashboard")

plt.savefig("outputs/dashboard.png")
plt.show()