1. READ MODE (r)
#1. Print full content.
with open("students.txt", "r") as f:
    print(f.read())
#2. Read only the first line.
with open("students.txt", "r") as f:
    print(f.readline())
#3. Read all lines into a list.
with open("students.txt", "r") as f:
    lines = f.readlines()
    print(lines)
#4. Print each line separately.
with open("students.txt", "r") as f:
    for line in f:
        print(line)
#5. Count number of students.
with open("students.txt", "r") as f:
    count = len(f.readlines())
    print("Number of students:", count)
#2. WRITE MODE (w)
⚠️ Old data will be deleted.
with open("students.txt", "w") as f:
    f.write("Ravi, 24, Jaipur\n")
    f.write("Anita, 22, Bhopal\n")
    f.write("Suresh, 25, Indore\n")
#Read after writing.
with open("students.txt", "r") as f:
    print(f.read())
#3. APPEND MODE (a).
with open("students.txt", "a") as f:
    f.write("Karan, 23, Pune\n")
#Verify appended content.
with open("students.txt", "r") as f:
    print(f.read())
4. READ & WRITE MODE (r+)
#10. Update Amit → Amit Kumar
with open("students.txt", "r+") as f:
    data = f.read()
    data = data.replace("Amit", "Amit Kumar")
    f.seek(0)
    f.write(data)
#11. Add Sneha at the end.
with open("students.txt", "r+") as f:
    f.seek(0, 2)   # move cursor to end
    f.write("Sneha, 20, Hyderabad\n")
