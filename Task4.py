import json
import os

DATA_FILE = "garage_data.json"


class Car:
    

    def __init__(self, car_number, full_name, age, racing_team, speed, capacity):
        self.set_car_number(car_number)
        self.set_full_name(full_name)
        self.set_age(age)
        self.set_racing_team(racing_team)
        self.set_speed(speed)
        self.set_capacity(capacity)

    def get_car_number(self):
        return self._car_number

    def get_full_name(self):
        return self._full_name

    def get_age(self):
        return self._age

    def get_racing_team(self):
        return self._racing_team

    def get_speed(self):
        return self._speed

    def get_capacity(self):
        return self._capacity

    def set_car_number(self, value):
        value = str(value).strip()
        if value == "":
            raise ValueError("Car Number cannot be empty.")
        self._car_number = value

    def set_full_name(self, value):
        value = str(value).strip()
        if value == "":
            raise ValueError("Full Name cannot be empty.")
        self._full_name = value

    def set_age(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Age must be a positive number.")
        self._age = value

    def set_racing_team(self, value):
        value = str(value).strip()
        if value == "":
            raise ValueError("Racing Team cannot be empty.")
        self._racing_team = value

    def set_speed(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Speed must be a positive number.")
        self._speed = value

    def set_capacity(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Capacity must be a positive number.")
        self._capacity = value

    def get_type(self):
        return "Car"

    def calculate_performance_score(self):
        return 0

    def display_info(self):
        print(f"Car Number      : {self._car_number}")
        print(f"Full Name       : {self._full_name}")
        print(f"Age             : {self._age}")
        print(f"Type            : {self.get_type()}")
        print(f"Racing Team     : {self._racing_team}")
        print(f"Speed           : {self._speed}")
        print(f"Capacity        : {self._capacity}")
        print(f"Performance Sc. : {self.calculate_performance_score():.2f}")

    def to_dict(self):
        return {
            "car_number": self._car_number,
            "full_name": self._full_name,
            "age": self._age,
            "type": self.get_type(),
            "racing_team": self._racing_team,
            "speed": self._speed,
            "capacity": self._capacity,
        }


class Racer(Car):
    def __init__(self, car_number, full_name, age, racing_team, speed, capacity,
                 races_completed, laps_completed):
        super().__init__(car_number, full_name, age, racing_team, speed, capacity)
        self.set_races_completed(races_completed)
        self.set_laps_completed(laps_completed)

    def get_races_completed(self):
        return self._races_completed

    def set_races_completed(self, value):
        value = int(value)
        if value < 0:
            raise ValueError("Races Completed cannot be negative.")
        self._races_completed = value

    def get_laps_completed(self):
        return self._laps_completed

    def set_laps_completed(self, value):
        value = int(value)
        if value < 0:
            raise ValueError("Laps Completed cannot be negative.")
        self._laps_completed = value

    def get_type(self):
        return "Racer"

    def calculate_performance_score(self):
        return (self._speed * 10) + (self._capacity * 1)

    def display_info(self):
        super().display_info()
        print(f"Races Completed : {self._races_completed}")
        print(f"Laps Completed  : {self._laps_completed}")

    def to_dict(self):
        data = super().to_dict()
        data["races_completed"] = self._races_completed
        data["laps_completed"] = self._laps_completed
        return data


class SupportVehicle(Car):
    def __init__(self, car_number, full_name, age, racing_team, speed, capacity,
                 crew_size, reliability_rating):
        super().__init__(car_number, full_name, age, racing_team, speed, capacity)
        self.set_crew_size(crew_size)
        self.set_reliability_rating(reliability_rating)

    def get_crew_size(self):
        return self._crew_size

    def set_crew_size(self, value):
        value = int(value)
        if value <= 0:
            raise ValueError("Crew Size must be a positive number.")
        self._crew_size = value

    def get_reliability_rating(self):
        return self._reliability_rating

    def set_reliability_rating(self, value):
        value = float(value)
        if value < 0 or value > 100:
            raise ValueError("Reliability Rating must be between 0 and 100.")
        self._reliability_rating = value

    def get_type(self):
        return "Support Vehicle"

    def calculate_performance_score(self):
        return (self._speed * 5) + (self._capacity * 5)

    def display_info(self):
        super().display_info()
        print(f"Crew Size       : {self._crew_size}")
        print(f"Reliability (%) : {self._reliability_rating}")

    def to_dict(self):
        data = super().to_dict()
        data["crew_size"] = self._crew_size
        data["reliability_rating"] = self._reliability_rating
        return data


garage = []  


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump([car.to_dict() for car in garage], f, indent=4)


def load_data():
    if not os.path.exists(DATA_FILE):
        return
    with open(DATA_FILE, "r") as f:
        records = json.load(f)
    for r in records:
        if r["type"] == "Racer":
            car = Racer(r["car_number"], r["full_name"], r["age"], r["racing_team"],
                        r["speed"], r["capacity"], r["races_completed"], r["laps_completed"])
        else:
            car = SupportVehicle(r["car_number"], r["full_name"], r["age"], r["racing_team"],
                                  r["speed"], r["capacity"], r["crew_size"], r["reliability_rating"])
        garage.append(car)


def find_by_number(car_number):
    car_number = str(car_number).strip()
    for car in garage:
        if car.get_car_number() == car_number:
            return car
    return None

def ask(prompt):
    return input(prompt).strip()


def ask_number(prompt):
    while True:
        try:
            return float(ask(prompt))
        except ValueError:
            print("Please enter a valid number.")


def ask_int(prompt):
    while True:
        try:
            return int(ask(prompt))
        except ValueError:
            print("Please enter a whole number.")

def check_in():
    print("\nCheck In a Car")

    car_number = ask("Car Number: ")
    if find_by_number(car_number):
        print(f"Error: Car Number '{car_number}' already exists.")
        return

    full_name = ask("Full Name: ")
    age = ask_number("Age (racing seasons): ")

    print("Type: 1) Racer   2) Support Vehicle")
    type_choice = ask("Choose 1 or 2: ")

    racing_team = ask("Racing Team: ")
    speed = ask_number("Speed: ")
    capacity = ask_number("Capacity: ")

    try:
        if type_choice == "1":
            races = ask_int("Number of Races Completed: ")
            laps = ask_int("Laps Completed: ")
            car = Racer(car_number, full_name, age, racing_team, speed, capacity, races, laps)
        else:
            crew = ask_int("Crew Size: ")
            reliability = ask_number("Reliability Rating (0-100): ")
            car = SupportVehicle(car_number, full_name, age, racing_team, speed, capacity, crew, reliability)

        garage.append(car)
        save_data()
        print("Car Checked In Successfully!")

    except ValueError as e:
        print(f"Error: {e}")


def view_garage():
    print(f"\nGarage: {len(garage)} cars")
    if not garage:
        print("The garage is empty.")
        return

    print(f"{'Number':<10}{'Name':<18}{'Type':<16}{'Team':<14}{'Speed':<8}{'Score':<8}")
    print("-" * 74)
    for car in garage:
        print(f"{car.get_car_number():<10}{car.get_full_name():<18}{car.get_type():<16}"
              f"{car.get_racing_team():<14}{car.get_speed():<8g}{car.calculate_performance_score():<8.1f}")


def tune_up():
    print("\nTune-Up a Car")
    view_garage()
    car_number = ask("\nEnter Car Number to update: ")
    car = find_by_number(car_number)
    if not car:
        print("Car not found.")
        return

    print("\nPress Enter to keep the current value.")
    try:
        new_val = ask(f"Full Name [{car.get_full_name()}]: ")
        if new_val:
            car.set_full_name(new_val)

        new_val = ask(f"Age [{car.get_age()}]: ")
        if new_val:
            car.set_age(new_val)

        new_val = ask(f"Racing Team [{car.get_racing_team()}]: ")
        if new_val:
            car.set_racing_team(new_val)

        new_val = ask(f"Speed [{car.get_speed()}]: ")
        if new_val:
            car.set_speed(new_val)

        new_val = ask(f"Capacity [{car.get_capacity()}]: ")
        if new_val:
            car.set_capacity(new_val)

        if isinstance(car, Racer):
            new_val = ask(f"Races Completed [{car.get_races_completed()}]: ")
            if new_val:
                car.set_races_completed(new_val)
            new_val = ask(f"Laps Completed [{car.get_laps_completed()}]: ")
            if new_val:
                car.set_laps_completed(new_val)
        else:
            new_val = ask(f"Crew Size [{car.get_crew_size()}]: ")
            if new_val:
                car.set_crew_size(new_val)
            new_val = ask(f"Reliability Rating [{car.get_reliability_rating()}]: ")
            if new_val:
                car.set_reliability_rating(new_val)

        save_data()
        print("Car updated successfully!")

    except ValueError as e:
        print(f"Error: {e}")


def retire():
    print("\nRetire a Car")
    view_garage()
    car_number = ask("\nEnter Car Number to retire: ")
    car = find_by_number(car_number)
    if not car:
        print("Car not found.")
        return

    car.display_info()
    confirm = ask("\nAre you sure you want to retire this car? (y/n): ")
    if confirm.lower() == "y":
        garage.remove(car)
        save_data()
        print("Car has been retired.")
    else:
        print("Cancelled.")


def find_car():
    print("\nFind a Car")
    query = ask("Search by name or car number: ").lower()
    results = [c for c in garage if query in c.get_car_number().lower() or query in c.get_full_name().lower()]

    if not results:
        print("No matching cars found.")
        return

    for car in results:
        print()
        car.display_info()


def report():
    print("\nGarage Report")
    if not garage:
        print("The garage is empty.")
        return

    total = len(garage)
    avg_score = sum(c.calculate_performance_score() for c in garage) / total
    print(f"Total Cars           : {total}")
    print(f"Average Performance  : {avg_score:.2f}")

    teams = {}
    for car in garage:
        team = car.get_racing_team()
        teams[team] = teams.get(team, 0) + 1

    print("Cars per Team:")
    for team, count in teams.items():
        print(f"  {team}: {count}")

def main():
    load_data()
    print(f"Loaded {len(garage)} car(s) from {DATA_FILE}.")

    while True:
        print("\nRADIATOR SPRINGS GARAGE")
        print("1) Check In a Car")
        print("2) View the Garage")
        print("3) Tune-Up (Update a Car)")
        print("4) Retire a Car")
        print("5) Find a Car")
        print("6) Garage Report")
        print("7) Exit")

        choice = ask("Choose an option: ")

        if choice == "1":
            check_in()
        elif choice == "2":
            view_garage()
        elif choice == "3":
            tune_up()
        elif choice == "4":
            retire()
        elif choice == "5":
            find_car()
        elif choice == "6":
            report()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please try again.")


if __name__ == "__main__":
    main()