import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


sns.set_theme(style="darkgrid",palette="mako",context="notebook",font_scale=1.1)

plt.rcParams["figure.dpi"]=120
plt.rcParams["axes.titleweight"]="bold"
plt.rcParams["axes.titlesize"]=14
plt.rcParams["figure.figsize"]=(10,6)

np.random.seed(42)

dates=pd.date_range("2025-01-01",periods=365,freq="D")
df=pd.DataFrame({"date":dates})

df["day_name"]=df["date"].dt.day_name()
df["month"]=df["date"].dt.month_name
df["is_weekend"]=df["date"].dt.dayofweek>=5

n=len(df)
weekend=df["is_weekend"].values

df["sleep_hours"]=(np.random.normal(7,1,n)+weekend*0.8).clip(4,10).round(1)
df["study_hours"]=(np.random.normal(4,1.5,n)-weekend*1.5).clip(0,9).round(1)
df["screen_time"] = (np.random.normal(5, 1.5, n) + weekend * 1.5 - 0.3 * df["study_hours"]).clip(1, 12).round(1)
df["spending"] = (np.random.normal(250, 80, n) + weekend * 200).clip(30, None).round(0)

mood = (5+ 0.6 * (df["sleep_hours"] - 7)+ 0.2 * df["study_hours"]- 0.2 * (df["screen_time"] - 5)+ np.random.normal(0, 1, n))
df["mood"] = mood.clip(1, 10).round(0).astype(int)

day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
month_order = ["January", "February", "March", "April", "May", "June","July", "August", "September", "October", "November", "December"]
df["day_name"] = pd.Categorical(df["day_name"], categories=day_order, ordered=True)
df["month"] = pd.Categorical(df["month"], categories=month_order, ordered=True)

df.to_csv("my_life_data.csv", index=False)
#print(df.head())
#print(df.describe().round(2))

fig, axes=plt.subplots(2,2,figsize=(14,9))
fig.suptitle("daily activities: distribution of daily habits ",fontsize=18,fontweight="bold")

habits=[("sleep_hours","sleep(hours)"),("study_hours","study(hours)"),("screen_time","screen time(hours)"),("spending","spending(rs)")]
colors=sns.color_palette("mako",n_colors=4)

for ax,(col,label),color in zip(axes.flat,habits,colors):

    sns.histplot(data=df,x=col,kde=True,bins=20,color=color,ax=ax)
    avg=df[col].mean()
    ax.axvline(avg,color="crimson",linestyle="--",linewidth=2,label=f"average:{avg:.1f}")
    ax.set_title(label)
    ax.set_xlabel(label)
    ax.set_ylabel("number of days")
    ax.legend()

#plt.tight_layout()
#plt.savefig("image1_distributions.png",dpi=300)
#plt.show()

#df["day_type"]=np.where(df["is_weekend"],"weekend","weekday")
#plt.figure(figsize=(10,6))
#sns.kdeplot(data=df,x="sleep_hours",hue="day_type",fill=True,alpha=0.5,linewidth=2,common_norm=False)
#plt.title("do i sleep more on holidays?")
#plt.xlabel("sleep(hours)")
#plt.ylabel("density")
#plt.savefig("image2_sleep_weekday_vs_weekend.png",dpi=300)
#plt.show()

#fig, axes=plt.subplots(1,2,figsize=(16,6))
#fig.suptitle("best days",fontsize=18,fontweight="bold")

#sns.boxplot(data=df,x="day_name",y="study_hours",hue="day_name",palette="mako",legend=False,ax=axes[0])
#axes[0].set_title("study hours by day")
#axes[0].set_xlabel("")
#axes[0].set_ylabel("study(hours)")
#axes[0].tick_params(axis="x",rotation=45)

#sns.violinplot(data=df,x="day_name",y="mood",hue="day_name",palette="rocket",legend=False,inner="quartile",ax=axes[1])
#axes[1].set_title("mood by day")
#axes[1].set_xlabel("")
#axes[1].set_ylabel("mood(1-10)")
#axes[1].tick_params(axis="x",rotation=45)

#plt.tight_layout()
#plt.savefig("image3_days_comparison.png",dpi=300)
#plt.show()

month_order = ["January", "February", "March", "April", "May", "June","July", "August", "September", "October", "November", "December"]

df["month"] = df["date"].dt.month_name() 

plt.figure(figsize=(12, 6))
ax = sns.barplot(data=df, x="month", y="screen_time",hue="month", palette="crest", legend=False, errorbar=None)
ax.set_title("avg daily screen time of month")
ax.set_xlabel("")
ax.set_ylabel("Screen time (hours)")
plt.xticks(rotation=45)

#plt.tight_layout()
#plt.savefig("images4_screen_time_by_month.png", dpi=300, bbox_inches="tight")
#plt.show()

cols = ["sleep_hours", "study_hours", "screen_time", "spending", "mood"]
corr = df[cols].corr()

mask = np.triu(np.ones_like(corr, dtype=bool))

plt.figure(figsize=(9, 7))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="vlag",center=0, vmin=-1, vmax=1, linewidths=1, square=True,cbar_kws={"shrink": 0.8, "label": "Correlation"})
plt.title("What Moves My Mood? Habit Correlations")
#plt.savefig("images5_correlation_heatmap.png", dpi=300, bbox_inches="tight")
#plt.show()

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Sleep, Screen Time and My Mood", fontsize=18, fontweight="bold")


sns.regplot(data=df, x="sleep_hours", y="mood", y_jitter=0.25,scatter_kws={"alpha": 0.5}, line_kws={"color": "crimson"},color=sns.color_palette("mako")[3], ax=axes[0])
axes[0].set_title("More Sleep, Better Mood?")
axes[0].set_xlabel("Sleep (hours)")
axes[0].set_ylabel("Mood (1-10)")

sns.scatterplot(data=df, x="screen_time", y="mood", hue="day_name",size="spending", sizes=(20, 200), alpha=0.7,palette="rocket", ax=axes[1])
axes[1].set_title("Screen Time vs Mood")
axes[1].set_xlabel("Screen time (hours)")
axes[1].set_ylabel("Mood (1-10)")

#plt.tight_layout()
#plt.savefig("images6_mood_relationships.png", dpi=300, bbox_inches="tight")
#plt.show()

df["sleep_7day"] = df["sleep_hours"].rolling(7).mean()
df["mood_7day"] = df["mood"].rolling(7).mean()

fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)
fig.suptitle("My Year: 7 Day Trends", fontsize=18, fontweight="bold")

sns.lineplot(data=df, x="date", y="sleep_hours", color="grey", alpha=0.3, ax=axes[0])
sns.lineplot(data=df, x="date", y="sleep_7day", color="teal", linewidth=2.5, ax=axes[0])
axes[0].set_ylabel("Sleep (hours)")
axes[0].set_xlabel("")

sns.lineplot(data=df, x="date", y="mood", color="grey", alpha=0.3, ax=axes[1])
sns.lineplot(data=df, x="date", y="mood_7day", color="crimson", linewidth=2.5, ax=axes[1])
axes[1].set_ylabel("Mood (1-10)")
axes[1].set_xlabel("Date")

#plt.tight_layout()
#plt.savefig("images7_trends.png", dpi=300, bbox_inches="tight")
#plt.show()

month_order = ["January", "February", "March", "April", "May", "June","July", "August", "September", "October", "November", "December"]

mood_table = df.pivot_table(index="day_name", columns="month",values="mood", aggfunc="mean", observed=False)
mood_table = mood_table[month_order]

plt.figure(figsize=(14, 6))
sns.heatmap(mood_table, annot=True, fmt=".1f", cmap="mako",linewidths=1, cbar_kws={"label": "Average mood"})
plt.title("My Mood Calendar: Average Mood by Day and Month")
plt.xlabel("")
plt.ylabel("")
plt.xticks(rotation=45)

#plt.tight_layout()
#plt.savefig("images8_mood_calendar.png", dpi=300, bbox_inches="tight")
#plt.show()

g = sns.pairplot(df, vars=["sleep_hours", "study_hours", "screen_time", "mood"],hue="day_name", palette="mako", corner=True,plot_kws={"alpha": 0.5}, height=2.5)
g.figure.suptitle("Every Habit vs Every Habit", y=1.02, fontsize=18, fontweight="bold")

g.savefig("images9_pairplot.png", dpi=300, bbox_inches="tight")
plt.show()