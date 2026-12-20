# Unit 5 - Q5.2: Student marks analysis and charts
import pandas as pd
import matplotlib.pyplot as plt
data={"Name":["Aarav","Diya","Kabir","Meera","Ishaan","Anaya","Vivaan","Sara"],
 "Python":[78,90,65,55,42,95,72,35],"Maths":[82,88,70,60,48,93,75,40],
 "DBMS":[75,92,68,58,45,96,70,38]}
df=pd.DataFrame(data)
subjects=["Python","Maths","DBMS"]
df["Total"]=df[subjects].sum(axis=1)
df["Percentage"]=df["Total"]/(len(subjects)*100)*100
df["Grade"]=df["Percentage"].apply(lambda p:"A" if p>=80 else "B" if p>=60 else "C" if p>=40 else "F")
print(df.to_string(index=False))
print("Subject averages:\\n",df[subjects].mean())
df.to_csv("student_performance.csv",index=False)
df[subjects].mean().plot(kind="bar",title="Average Marks by Subject",ylabel="Marks")
plt.tight_layout(); plt.savefig("subject_average.png"); plt.close()
df["Grade"].value_counts().plot(kind="pie",autopct="%1.1f%%",title="Grade Distribution")
plt.ylabel(""); plt.tight_layout(); plt.savefig("grade_distribution.png"); plt.close()
df["Percentage"].plot(kind="hist",bins=6,title="Percentage Distribution")
plt.xlabel("Percentage"); plt.tight_layout(); plt.savefig("percentage_histogram.png"); plt.close()
print("Saved CSV and three PNG charts.")
