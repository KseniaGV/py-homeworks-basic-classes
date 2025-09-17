class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecture, course, grade):     #реализован метод rate_lecture()
        if isinstance(lecture, Lecturer) and course in lecture.courses_attached and course in self.courses_in_progress:
            if course in lecture.grades:
                lecture.grades[course] += [grade]
            else:
                lecture.grades[course] = [grade]
        else:
            return 'Ошибка'


    def average(self):
        key = self.grades.keys()
        gr = []
        sum = 0
        for k in key:
            grades = self.grades[k]
            gr += grades

        for i in gr:
            sum += i
        return sum / len(gr)

    def __eq__(self, other):
        if not isinstance(other, Student):
            print('Такого студента нет')
            return
        return self.average() == other.average()

    def __lt__(self, other):
        if not isinstance(other, Student):
            print('Такого студента нет')
            return
        return self.average() < other.average()

    def __gt__(self, other):
        if not isinstance(other, Student):
            print('Такого студента нет')
            return
        return self.average() > other.average()

    def __str__(self):      #Перегружен str
        return (f'Имя: {self.name}' '\n'
                f'Фамилия: {self.surname}' '\n'
                f'Средняя оценка за домашние задания: {self.average()}' '\n'
                f'Курсы в процессе изучения: {', '.join(self.courses_in_progress)}' '\n'
                f'Завершенные курсы: {', '.join(self.finished_courses)}')


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}

    def average(self):
        key = self.grades.keys()
        gr = []
        sum = 0
        for k in key:
            grades = self.grades[k]
            gr += grades

        for i in gr:
            sum += i
        return sum / len(gr)

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            print('Такого лектора нет')
            return
        return self.average() == other.average()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            print('Такого лектора нет')
            return
        return self.average() < other.average()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            print('Такого лектора нет')
            return
        return self.average() > other.average()

    def __str__(self):      #Перегружен str для всех классов
        return (f'Имя: {self.name}''\n'
                f'Фамилия: {self.surname}''\n'
                f'Средняя оценка за лекции: {self.average()}')

class Reviewer (Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []

    def __str__(self):      #Перегружен str для всех классов
        return (f'Имя: {self.name}' '\n'
                f'Фамилия: {self.surname}')

    def rate_hw(self, student, course, grade):   #метод выставления оценок студентам.
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Константин', 'Денежко')
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Мария', 'Смирнова')
student1 = Student('Ольга', 'Алехина', 'Ж')
student2 = Student('Анна', 'Ефремова', 'Ж')

print(isinstance(lecturer1, Mentor))  #Проверка через isinstance() возвращает True.
print(isinstance(reviewer1, Mentor))
print(lecturer1.courses_attached) #Атрибуты courses_attached корректно наследуются и инициализируются пустым списком.
print(reviewer1.courses_attached)

student1.courses_in_progress += ['Python', 'Java', 'DevOps']
student2.courses_in_progress += ['Python', 'Java', 'C++']
lecturer1.courses_attached += ['Python', 'C++', 'Java']
lecturer2.courses_attached += ['Python', 'DevOps', 'C++']
reviewer1.courses_attached += ['Python', 'Java']
reviewer2.courses_attached += ['C++', 'Java', 'DevOps']
student1.finished_courses += ['C++']
student2.finished_courses += ['Java']


reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Java', 8)
reviewer2.rate_hw(student2, 'C++', 10)
reviewer2.rate_hw(student2, 'Java', 7)
reviewer1.rate_hw(student2, 'Python', 8)

student1.rate_lecture(lecturer1, 'Python', 7)
student1.rate_lecture(lecturer2, 'DevOps', 9)
student2.rate_lecture(lecturer2, 'C++', 10)
student2.rate_lecture(lecturer1, 'C++', 9)
student2.rate_lecture(lecturer2, 'Python', 10)

print(reviewer1, end='\n\n')
print(lecturer1, end='\n\n')
print(student1, end='\n\n')
print(reviewer2, end='\n\n')
print(lecturer2, end='\n\n')
print(student2, end='\n\n')
print()

#Реализовано сравнение
print(f'Средняя оценка студента {student1.name} равна студенту {student2.name} - {student1 == student2}')
print(f'Средняя оценка студента {student1.name} больше студента {student2.name}  - {student1 > student2}')
print(f'Средняя оценка студента {student1.name} меньше студента {student2.name} - {student1 < student2}')
print(f'Средняя оценка лектора {lecturer1.name} равна лектору {lecturer2.name} - {lecturer1 == lecturer2}')
print(f'Средняя оценка лектора {lecturer1.name} меньше лектора {lecturer2.name} - {lecturer1 < lecturer2}')
print(f'Средняя оценка лектора {lecturer1.name} больше лектора {lecturer2.name} - {lecturer1 > lecturer2}')
print()

student_list = [student1, student2]
lecturer_list = [lecturer2, lecturer1]

#Подсчет средней оценки студентов по курсу
def student_rating(student_list, course_name):
    summ = 0
    grades_summ = 0
    grades_list = []
    for stud in student_list:
        if course_name in stud.grades:
            grades_list += stud.grades[course_name]
            summ += 1
        else:
            return 'Ошибка'
    for i in grades_list:
        grades_summ += i

    return f'Средняя оценка за курс {course_name}: {grades_summ / summ}'

#Подсчет средней оценки лекторов по курсу
def lecturer_rating(lecturer_list, course_name):
    summ = 0
    grades_summ = 0
    grades_list = []
    for lect in lecturer_list:
        if course_name in lect.grades:
            grades_list += lect.grades[course_name]
            summ += 1
        else:
            return 'Ошибка'
    for i in grades_list:
        grades_summ += i

    return f'Средняя оценка за курс {course_name}: {grades_summ / summ}'



print(student_rating(student_list, 'Python'))
print(student_rating(student_list, 'Java'))
print()
print(student_rating(lecturer_list, 'Python'))
print(student_rating(lecturer_list, 'C++'))