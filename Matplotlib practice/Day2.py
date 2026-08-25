import matplotlib.pyplot as plt
 #scatter plot 
subjects=["hindi","english","maths","chemistry","physics"]
Marks=[99,89,78,92,94]
plt.scatter(subjects,Marks,label="Marksheet")
plt.title("Marksheet")
plt.xlabel("subjects")
plt.ylabel("Marks")
plt.legend()
plt.show()

#Vertical Bar plot
subjects=["hindi","english","maths","chemistry","physics"]
Marks=[99,89,78,92,94]
plt.bar(subjects,Marks,label="Marksheet")
plt.title("Marksheet")
plt.xlabel("subjects")
plt.ylabel("Marks")
plt.legend()
plt.show()

#horizontal bar plot
subjects=["hindi","english","maths","chemistry","physics"]
Marks=[99,89,78,92,94]
plt.barh(subjects,Marks,label="Marksheet")
plt.title("Marksheet")
plt.xlabel("subjects")
plt.ylabel("Marks")
plt.legend()
plt.show()

#histogram
marks=[45,52,60,97,90,87,67,93,57,92,37]
plt.hist(marks)
plt.xlabel("Marks")
plt.ylabel("No. of Students")
plt.legend()
plt.show()

#pie chart
subjects=["hindi","english","maths","chemistry","physics"]
Marks=[99,89,78,92,94]
plt.pie(Marks, autopct="%1.1f%%")
plt.title("marksheet")
plt.show()
