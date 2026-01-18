import csv
import os

# Check if file exists
if not os.path.exists("students.csv"):
    print("Error: students.csv not found in this folder!")
    exit()

# Function to calculate grade
def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

# Function to analyze student data
def analyze_students():
    total_marks = 500
    results = []

    try:
        with open("students.csv", "r") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                name = row["Name"]
                obtained_marks = int(row["Marks"])
                percentage = (obtained_marks / total_marks) * 100
                grade = calculate_grade(percentage)
                results.append({
                    "Name": name,
                    "Marks": obtained_marks,
                    "Percentage": round(percentage, 2),
                    "Grade": grade
                })
    except Exception as e:
        print("Error reading CSV:", e)
        exit()

    # Save results to output.txt
    with open("output.txt", "w") as file:
        for student in results:
            file.write(
                f"Student Name: {student['Name']}\n"
                f"Obtained Marks: {student['Marks']}\n"
                f"Percentage: {student['Percentage']}%\n"
                f"Grade: {student['Grade']}\n"
                "-------------------------\n"
            )

    # Summary
    percentages = [s["Percentage"] for s in results]
    print(f"Highest Percentage: {max(percentages)}%")
    print(f"Lowest Percentage: {min(percentages)}%")
    print(f"Average Percentage: {round(sum(percentages)/len(percentages),2)}%")
    print("Results saved in output.txt")

analyze_students()
