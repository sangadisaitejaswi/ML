import matplotlib.pyplot as plt

# Sample data
subjects = ["Maths", "Science", "English", "Computer"]
averages = [85, 78, 92, 88]

labels = ["Passed", "Failed"]
counts = [80, 20]


# ---------------- BAR CHART ----------------

plt.figure(figsize=(10, 5))

plt.bar(subjects, averages)

plt.title("Subject Averages")
plt.xlabel("Subject")
plt.ylabel("Average Score")

plt.savefig("chart.png")

plt.show()
