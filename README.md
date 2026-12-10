# My Life in Data

A visual story of one year of daily habits (sleep, study, screen time,
spending and mood), built with **seaborn** and **matplotlib**.

## What this project shows
- How my days are distributed (histograms and KDE plots)
- Which weekdays and months are my best (box, violin and bar plots)
- What actually affects my mood (correlation heatmap and regression plots)
- Long-term trends and a mood calendar (line plots, pivot heatmap, pairplot)

## Key findings
- [Example: I sleep about 0.8 hours more on weekends]
- [Example: Sleep has the strongest positive link with mood]
- [Example: Higher screen time goes with lower mood]

## Preview
![Distributions](images/01_distributions.png)
![Mood calendar](images/08_mood_calendar.png)
![Correlation heatmap](images/05_correlation_heatmap.png)

## Seaborn techniques used
`histplot` · `kdeplot` · `boxplot` · `violinplot` · `barplot` · `heatmap` ·
`regplot` · `scatterplot` · `lineplot` · `pairplot` · custom themes and palettes

## How to run
```
pip install -r requirements.txt
python project.py
```

## Data note
The data in this repo is [sample data generated with a fixed random seed /
my own tracked data]. The code works with any CSV that has the same columns.

## Author
[Yash Jadav], first-year B.Tech student
