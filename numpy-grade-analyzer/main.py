import numpy as np

array = np.genfromtxt("grades.csv", delimiter=",", skip_header=1, dtype=None)

#function that needs the name of a student and returns his average
def student_data (name):
    for i in range(len(array)) :
        if array[i][0] == name :
            total = array[i][1] + array[i][2]
            break
    return total/2


#function that need the number of a subject(column in csv) and returns the average of the class in this subject
def subject_data (subject) :
    total = 0
    if subject == 1 :
        for i in range(len(array)) :
            total += array[i][1]
    elif subject == 2 :
        for i in range(len(array)) :
            total+= array[i][2]
    return total/array.size


#function that finds students who fail to pass and returns a list with their names
def fail_to_pass() :
    failers = []
    for i in range (len(array)) :
        avg = (array[i][1] + array[i][2])/2
        if avg< 12 :
            failers.append(array[i][0])
    return failers



#main program


while True :

    print("1. Student data")
    print("2.Subject data")
    print("3.See who didnt pass")
    print("4.Exit")

    choice = int(input("Please select an option:"))

    if choice == 1 :
        name = input("Please search a student by name.")
        print("The student with name " , name , " has: " , student_data(name))

    elif choice == 2 :

        while True :
            subject = int(input("Please select 1 for physics or 2 for mathematics."))
            if subject == 1 or subject == 2 :
                break
        print(f"The average grade for this subject is {subject_data(subject)}.")

    elif choice == 3 :
        print(f"Students who did not pass the exam: {fail_to_pass()}")

    elif choice == 4:
        break

print("End of program!")






