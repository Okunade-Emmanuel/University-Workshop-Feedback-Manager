# Unit 7 Assignment: University Workshop Feedback Manager

# Question 1: String manipulation
raw_feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

cleaned_feedback = raw_feedback.strip()
cleaned_feedback = cleaned_feedback.lower()
cleaned_feedback = cleaned_feedback.replace("speaker", "presenter")
cleaned_feedback = " ".join(cleaned_feedback.split())
final_feedback = cleaned_feedback.title()

print(f"Cleaned Feedback: {final_feedback}")

# Question 2: Write three feedback messages
feedback_list = [
    "The Presenter Was Great But The Room Was Cold",
    "The Workshop Was Informative And Well Organized",
    "The Presentation Was Great And Easy To Understand"
]

with open("feedback.txt", "w", encoding="utf-8") as file:
    for feedback in feedback_list:
        file.write(feedback + "\n")

print("Three feedback messages successfully saved.")

# Question 2: Read the feedback file
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

# Question 2: Append one more feedback message
new_feedback = "The Speaker Was Great And Answered Questions Clearly"

with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write(new_feedback + "\n")

print("New feedback successfully added.")

with open("feedback.txt", "r", encoding="utf-8") as file:
    print("\nUpdated Feedback List:")
    for line in file:
        print(line.strip())

# Question 3: Handle file-related exceptions
try:
    with open("feedback.txt", "r", encoding="utf-8") as file:
        print("Workshop Feedback:")
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

except PermissionError:
    print("Permission denied. Close the file and try again.")

finally:
    print("Operation completed.")

# Question 4: Count entries containing the complete word "great"
total_feedback = 0
great_mentions = 0

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        total_feedback += 1
        if "great" in line.lower().split():
            great_mentions += 1

# Write the summary file
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("=== Workshop Feedback Summary ===\n")
    file.write(f"Total Feedback: {total_feedback}\n")
    file.write(f"Mentions of 'Great': {great_mentions}\n")

# Display the summary
print("=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {great_mentions}")
