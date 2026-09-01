import matplotlib.pyplot as plt
import numpy as np

x = [1,2,3,4]
y = [5,6,7,8]
plt.plot(x,y)
plt.show()

#real data

# Oscar winner Movies
oscar_movies = [
    "The Dark Knight",
    "The Hurt Locker",
    "The Artist"
    "Argo"
]
years = [2008,2009,2010,2011,2012]
oscar_revenue = [1005,170,427,133,232]

#plot
plt.plot(years, oscar_revenue)
plt.title("Oscar Movies Revenue in each Year")
plt.xlabel("Years")
plt.ylabel("Revenue(in $M)")

# non-Oscar movies 
non_oscar_movies = ["Slumdog Millenaire", "Avatar","Inception","Hugo","Lincoln"]
non_oscar_revenue = [378,2788,829,185,275]
plt.style.use("ggplot")

plt.plot(years, oscar_revenue, label="Oscar Movies")
plt.plot(years, non_oscar_revenue, "<-y", label="Non-Oscar Movies")

plt.title("Oscar Movies vs Non-Oscar Movies Revenue")
plt.xlabel("Year")
plt.ylabel("Revenue (in $M)")

plt.legend()
plt.grid()
plt.show()

#real data

# Oscar winner Movies
oscar_movies = [
    "The Dark Knight",
    "The Hurt Locker",
    "The Artist"
    "Argo"
]
years = [2008,2009,2010,2011,2012]
oscar_revenue = [1005,170,427,133,232]

#plot
plt.plot(years, oscar_revenue)
plt.title("Oscar Movies Revenue in each Year")
plt.xlabel("Years")
plt.ylabel("Revenue(in $M)")
plt.tight_layout()
plt.savefig("final_plot.png")

# Oscar winner Movies
oscar_movies = [
    "The Dark Knight",
    "The Hurt Locker",
    "The Artist"
    "Argo"
]
years = [2008,2009,2010,2011,2012]
oscar_revenue = [1005,170,427,133,232]
plt.title("Oscar Movies Revenue in each Year")
plt.xlabel("Years")
plt.ylabel("Revenue(in $M)")
plt.bar(years, oscar_revenue, color="purple")

for i in range (len(years)):
    plt.text(years[i], oscar_revenue[i]+20, str(oscar_revenue[i]),ha="center")

plt.ylim(0, max(oscar_revenue)+100)
plt.xlim(min(years), max(years)+2)

