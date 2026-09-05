import matplotlib.pyplot as plt
students = ["A", "B", "C", "D", "E", "F", "G", "H"]
marks = [78, 85, 62, 90, 74, 88, 69, 95]
attendance = [85, 90, 75, 95, 80, 92, 78, 98]
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Line Plot - Marks
axes[0, 0].plot(
    students,
    marks,
    marker="o",
    linestyle="-",
    linewidth=2
)
axes[0, 0].set_title("Student Marks")
axes[0, 0].set_xlabel("Students")
axes[0, 0].set_ylabel("Marks")
axes[0, 0].grid(True)

# Line Plot - Attendance
axes[0, 1].plot(
    students,
    attendance,
    marker="s",
    linestyle="--",
    linewidth=2
)
axes[0, 1].set_title("Student Attendance")
axes[0, 1].set_xlabel("Students")
axes[0, 1].set_ylabel("Attendance (%)")
axes[0, 1].grid(True)

# Bar Chart - Marks
axes[1, 0].bar(students, marks)
axes[1, 0].set_title("Marks Comparison")
axes[1, 0].set_xlabel("Students")
axes[1, 0].set_ylabel("Marks")

# Bar Chart - Attendance
axes[1, 1].bar(students, attendance)
axes[1, 1].set_title("Attendance Comparison")
axes[1, 1].set_xlabel("Students")
axes[1, 1].set_ylabel("Attendance (%)")

# Main Title
plt.suptitle(
    "Student Performance Analysis",
    fontsize=16
)

# Adjust layout
plt.tight_layout()


plt.savefig(
    "student_performance.png",
    dpi=300,
    bbox_inches="tight"
)

# Display
plt.show()