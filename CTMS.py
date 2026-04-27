class Course:
    def __init__(self, name):
        self.name = name


class Faculty:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject


class Classroom:
    def __init__(self, room_no):
        self.room_no = room_no


class TimetableSystem:
    def __init__(self):
        self.courses = []
        self.faculty = []
        self.classrooms = []
        self.timetable = {}

    def add_course(self, name):
        self.courses.append(Course(name))

    def add_faculty(self, name, subject):
        self.faculty.append(Faculty(name, subject))

    def add_classroom(self, room_no):
        self.classrooms.append(Classroom(room_no))

    def generate_timetable(self):
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        slots = ["9AM", "11AM", "1PM", "3PM"]
        index = 0

        for day in days:
            self.timetable[day] = {}

            for slot in slots:
                if index < len(self.courses):
                    course = self.courses[index]
                    faculty = self.faculty[index % len(self.faculty)]
                    classroom = self.classrooms[index % len(self.classrooms)]

                    self.timetable[day][slot] = (
                        course.name,
                        faculty.name,
                        classroom.room_no
                    )
                    index += 1
                else:
                    self.timetable[day][slot] = ("Free", "-", "-")

    def display_timetable(self):
        for day, slots in self.timetable.items():
            print(f"\n{day}")
            for time, details in slots.items():
                print(f"{time} -> Course: {details[0]}, Faculty: {details[1]}, Room: {details[2]}")


# Main Program
system = TimetableSystem()

# Adding data
system.add_course("Maths")
system.add_course("Physics")
system.add_course("Chemistry")
system.add_course("Computer Science")

system.add_faculty("Mr. Rao", "Maths")
system.add_faculty("Mrs. Devi", "Physics")
system.add_faculty("Mr. Kumar", "Chemistry")

system.add_classroom("101")
system.add_classroom("102")

# Generate timetable
system.generate_timetable()

# Display timetable
system.display_timetable()