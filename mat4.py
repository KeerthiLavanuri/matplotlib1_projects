#favorite programming language
import matplotlib.pyplot as plt
languages = ["Python", "Java", "C++", "JavaScript"]
votes = [50, 20, 15, 15]
plt.bar(languages,votes,width=0.5,color='r')
plt.xlabel("language")
plt.ylabel("votes")
plt.title("favorite programming language")
plt.show()
