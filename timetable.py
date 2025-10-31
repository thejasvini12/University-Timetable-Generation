import random

def generate_timetable(subjects, teachers, rooms, times):
    timetable = []
    for subject in subjects:
        entry = {
            'Subject': subject,
            'Teacher': random.choice(teachers),
            'Room': random.choice(rooms),
            'Time': random.choice(times)
        }
        timetable.append(entry)
    return timetable

def calculate_conflicts(timetable):
    conflicts = 0
    for i in range(len(timetable)):
        for j in range(i + 1, len(timetable)):
            if timetable[i]['Time'] == timetable[j]['Time']:
                if (timetable[i]['Teacher'] == timetable[j]['Teacher'] or
                    timetable[i]['Room'] == timetable[j]['Room']):
                    conflicts += 1
    return conflicts

def generate_neighbor(timetable):
    neighbor = [dict(entry) for entry in timetable]
    i, j = random.sample(range(len(timetable)), 2)
    neighbor[i]['Time'], neighbor[j]['Time'] = neighbor[j]['Time'], neighbor[i]['Time']
    return neighbor

def hill_climbing(subjects, teachers, rooms, times):
    current = generate_timetable(subjects, teachers, rooms, times)
    current_conflicts = calculate_conflicts(current)
    print("\nInitial Conflicts:", current_conflicts)
    print("Initial Timetable:")
    for entry in current:
        print(entry)
    print("-" * 50)
    while True:
        neighbor = generate_neighbor(current)
        neighbor_conflicts = calculate_conflicts(neighbor)
        if neighbor_conflicts < current_conflicts:
            current = neighbor
            current_conflicts = neighbor_conflicts
        else:
            break
    print("Final Conflicts:", current_conflicts)
    print("Optimized Timetable:")
    for entry in current:
        print(entry)

print("===== UNIVERSITY TIMETABLE GENERATION USING HILL CLIMBING =====")
num_subjects = int(input("Enter number of subjects: "))
subjects = [input(f"Enter Subject {i+1} name: ") for i in range(num_subjects)]
num_teachers = int(input("\nEnter number of teachers: "))
teachers = [input(f"Enter Teacher {i+1} name: ") for i in range(num_teachers)]
num_rooms = int(input("\nEnter number of rooms: "))
rooms = [input(f"Enter Room {i+1} name: ") for i in range(num_rooms)]
num_times = int(input("\nEnter number of available time slots: "))
times = [input(f"Enter Time Slot {i+1} (e.g., Mon-Morning): ") for i in range(num_times)]
hill_climbing(subjects, teachers, rooms, times)
