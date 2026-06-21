from dataclasses import dataclass, field


# Клас викладача
@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set

    assigned_subjects: set = field(default_factory=set)


def create_schedule(subjects, teachers):
    
    # Створюю множину непокритих предметів, зберігаючи копію списку у окремій змінній
    uncovered_subjects = subjects.copy()

    schedule = []
    
    # Цикл повторюватиметься, доки множина з непокритими предметами не порожня
    while uncovered_subjects:

        best_teacher = None
        best_subjects = set()

        # Здійснюю пошук найкращого викладача для предмету
        for teacher in teachers:
            
            # І завдяки перетину множин (&) визначаю для кожного викладача предмет
            subjects_can_cover = (
                teacher.can_teach_subjects & uncovered_subjects
            )

            if not subjects_can_cover:
                continue

            # Також якщо є кілька однакових кандидатів, порівнюю їхній вік та обираю наймолодшого
            if (
                len(subjects_can_cover) > len(best_subjects)
                or (
                    len(subjects_can_cover) == len(best_subjects)
                    and best_teacher
                    and teacher.age < best_teacher.age
                )
                or best_teacher is None
            ):
                best_teacher = teacher
                best_subjects = subjects_can_cover

        # Якщо викладач так і не був знайдений, то аалгоритм повертає None
        if best_teacher is None:
            return None
        
        # За виконання всіх умов та порівнянь, предмети назначаються обраному викладачу
        best_teacher.assigned_subjects = best_subjects

        schedule.append(best_teacher)
        
        # Тут я видаляю покриті предмети
        uncovered_subjects -= best_subjects

    return schedule

# Тестування
if __name__ == "__main__":

    subjects = {
        "Математика",
        "Фізика",
        "Хімія",
        "Інформатика",
        "Біологія"
    }

    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"}
        ),

        Teacher(
            "Марія",
            "Петренко",
            38,
            "m.petrenko@example.com",
            {"Хімія"}
        ),

        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"}
        ),

        Teacher(
            "Наталія",
            "Шевченко",
            29,
            "n.shevchenko@example.com",
            {"Біологія", "Хімія"}
        ),

        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"}
        ),

        Teacher(
            "Олена",
            "Гриценко",
            42,
            "o.grytsenko@example.com",
            {"Біологія"}
        )
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:

        print("Розклад занять:\n")

        for teacher in schedule:

            print(
                f"{teacher.first_name} {teacher.last_name}, "
                f"{teacher.age} років, "
                f"email: {teacher.email}"
            )

            print(
                f"   Викладає предмети: "
                f"{', '.join(teacher.assigned_subjects)}\n"
            )

    else:
        print(
            "Неможливо покрити всі предмети "
            "наявними викладачами."
        )