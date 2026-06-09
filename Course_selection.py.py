def check_user():
    mojaz_users = ["111","222","333","444","555"]
    uid = input("Enter your user-id: ")
    if uid in mojaz_users:
        print("---------------------------------")
        return uid
    print("---------------------------------")
    return False

def show_courses(courses):
    for i in courses:
        print(courses[i])
        print("----------------------------------------")

def choose_courses(current_uid, courses):
    course_id = input("Enter course id: ")
    if course_id not in courses:
        print("there is no course with this id!")
        print("---------------------------------")
        return
    for course in students[current_uid]["selected_courses"]:
        if course["course_id"] == course_id:
            print("you already selected this course.")
            print("---------------------------------")
            return
    if students[current_uid]["selected_units"] + courses[course_id]["unit"] > 20:
        print("you have selected extra courses, the number of your selected courses is more than 20...")
        print("---------------------------------")
        return
    if courses[course_id]["free_capacity"] == 0:
        print("you cant't select this course, the capacity is full...")
        print("---------------------------------")
        return
    students[current_uid]["selected_courses"].append(courses[course_id])
    students[current_uid]["selected_units"] += courses[course_id]["unit"]
    courses[course_id]["free_capacity"] -= 1
    print(f"Course {courses[course_id]['name']} added successfully!")
    print("---------------------------------")

def remove_courses(current_uid, courses):
    course_id = input("Enter course id: ")
    found = False
    for course in students[current_uid]["selected_courses"]:
        if course["course_id"] == course_id:
            found = True
            break
    if not found:
        print("you can't remove a course that you didn't choose!!!")
        print("---------------------------------")
        return
    for course in students[current_uid]["selected_courses"]:
        if course["course_id"] == course_id:
            students[current_uid]["selected_courses"].remove(course)
            students[current_uid]["selected_units"] -= course["unit"]
            courses[course_id]["free_capacity"] += 1
            print(f"Course {course['name']} removed successfully!")
            break
    print("---------------------------------")

def show_selected(current_uid):
    print(f"your selected courses:")
    print()
    if not students[current_uid]["selected_courses"]:
        print("No courses selected yet!")
    for course in students[current_uid]["selected_courses"]:
        print(f"ID: {course['course_id']}, Name: {course['name']}, Unit: {course['unit']}")
        print("---------------------------------")
    print(f"your selected units: {students[current_uid]['selected_units']}")
    print("---------------------------------")

def save_exit(current_uid):
    if students[current_uid]["selected_units"] < 12:
        print("you didn't select enough courses, the number of your selected courses is less than 12...")
        print("Try again...")
        print("---------------------------------")
        return menu(current_uid)
    for course in students[current_uid]["selected_courses"]:
        if course not in students[current_uid]["final_selected"]:
            students[current_uid]["final_selected"].append(course)
    print("your selected courses added to system successfully.")
    print()
    print("your final Selected:")
    print()
    for course in students[current_uid]["final_selected"]:
        print(f"ID: {course['course_id']}, Name: {course['name']}")
        print("---------------------------------")
    print(f"See you next time dear {current_uid}.")

def menu(current_uid):
    while True:
        print("Enter number of action: ")
        print("1. show courses")
        print("2. choose courses")
        print("3. remove courses") 
        print("4. show selected")
        print("5. save and exit")
        print("----------------------------------")
        chose = input("your choice: ")
        print("----------------------------------")
        if chose == "1":
            show_courses(courses)
        elif chose == "2":
            choose_courses(current_uid, courses)
        elif chose == "3":
            remove_courses(current_uid, courses)
        elif chose == "4":
            show_selected(current_uid)
        elif chose == "5":
            save_exit(current_uid)
            print("Goodbye!")
            break
        else:
            print("invalid action! try again...")
            print("---------------------------------")

courses = {
    "1" : {"course_id": "1", "name":"Operation System", "unit":3, "free_capacity":25, "pish_niaz":"-"},
    "2" : {"course_id": "2", "name":"Operation System 2", "unit":3, "free_capacity":20, "pish_niaz":"1"},
    "3" : {"course_id": "3", "name":"Math 1", "unit":3, "free_capacity":45, "pish_niaz":"-"},
    "4" : {"course_id": "4", "name":"Math 2", "unit":3, "free_capacity":40, "pish_niaz":"3"},
    "5" : {"course_id": "5", "name":"Security", "unit":3, "free_capacity":32, "pish_niaz":"1"},
    "6" : {"course_id": "6", "name":"Mabani Programming", "unit":1, "free_capacity":50, "pish_niaz":"-"},
    "7" : {"course_id": "7", "name":"Programming C#", "unit":3, "free_capacity":20, "pish_niaz":"6"},
    "8" : {"course_id": "8", "name":"Network", "unit":3, "free_capacity":25, "pish_niaz":"-"},
    "9" : {"course_id": "9", "name":"Web Design 1", "unit":2, "free_capacity":35, "pish_niaz":"-"},
    "10" : {"course_id": "10", "name":"Web Design 2", "unit":3, "free_capacity":30, "pish_niaz":"9"}
}

students = {
    "111" : {"selected_courses" : [], "selected_units" : 0, "final_selected" : []},
    "222" : {"selected_courses" : [], "selected_units" : 0, "final_selected" : []},
    "333" : {"selected_courses" : [], "selected_units" : 0, "final_selected" : []},
    "444" : {"selected_courses" : [], "selected_units" : 0, "final_selected" : []},
    "555" : {"selected_courses" : [], "selected_units" : 0, "final_selected" : []}
}

question_continue = input("do you want to select courses? (y/n) ")
if question_continue == "y":
    user = check_user()
    if user != False:
        print(f"Welcome student {user}")
        print("----------------------------------")
        menu(user)
    else:
        print("you are not our student!")
else:
    print(f"Goodbye! See you next time dear.")