import plotly.express as px

# Sample data
subjects = ["Maths", "Science", "English", "Computer"]
averages = [85, 78, 92, 88]

labels = ["Passed", "Failed"]
counts = [80, 20]


# ---------------- BAR CHART ----------------

fig = px.bar(
    x=subjects,
    y=averages,
    title="Subject Averages",
    labels={
        "x": "Subject",
        "y": "Average Score"
    }
)

fig.show(renderer="browser")
