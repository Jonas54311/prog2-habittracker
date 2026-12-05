import json

class Habit:
    def __init__(self, name: str, completed=False) -> None:
        self.name = name
        self.completed = completed

class Daily_habit(Habit):
    def __init__(self, name: str, completed=False, streak=0) -> None:
        super().__init__(name, completed)
        self.__streak = streak

    def get_streak(self) -> int:
        return self.__streak

    def update_streak(self, day):
        if self.completed:
            self.completed = False
            self.__streak += 1
        else:
            self.__streak = 0

class Weekly_habit(Habit):
    def __init__(self, name: str, completed=False, streak=0) -> None:
        super().__init__(name, completed)
        self.__streak = streak

    def get_streak(self) -> int:
        return self.__streak

    def update_streak(self, day):
        if day % 7 == 0:
            if self.completed:
                self.completed = False
                self.__streak += 1
            else:
                self.__streak = 0

class Habit_manager:
    def __init__(self) -> None:
        self.__habits = {
            "one_time": [],
            "daily": [],
            "weekly": []
        }
        self.__day = 0
        self.user_name = ""
        self.__habit_types = {
            "one_time": Habit,
            "daily": Daily_habit,
            "weekly": Weekly_habit
        }
        self.filename = "habit_info.json"

    def get_habits(self) -> dict:
        return self.__habits

    def delete_habit(self, type, id):
        del self.__habits[type][id]

    def new_habit(self, type, name):
        self.__habits[type].append(self.__habit_types[type](name))

    def complete_habit(self, type, id):
        self.__habits[type][id].completed = True

    def get_day(self) -> int:
        return self.__day

    def new_day(self):
        self.__day += 1
        for habit in self.__habits["daily"] + self.__habits["weekly"]:
            habit.update_streak(self.__day)
        for habit in self.__habits["one_time"]:
            if habit.completed:
                del habit

    def save(self):
        habits_data = {"one_time": [], "daily": [], "weekly": []}
        for hab_type in self.__habits.keys():
            for habit in self.__habits[hab_type]:
                try:
                    habits_data[hab_type].append({
                        "name": habit.name,
                        "completed": habit.completed,
                        "streak": habit.get_streak()
                    })
                except AttributeError:
                    habits_data[hab_type].append({
                        "name": habit.name,
                        "completed": habit.completed
                        })

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump({"habits": habits_data, "day": self.__day, "name": self.user_name}, file, indent=4, ensure_ascii=False)

    def load(self) -> bool:
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                file_content = json.load(file)
            self.__day = file_content["day"]
            self.user_name = file_content["name"]
            for hab_type in file_content["habits"].keys():
                for habit in file_content["habits"][hab_type]:
                    try:
                        self.__habits[hab_type].append(self.__habit_types[hab_type](habit["name"], habit["completed"], habit["streak"]))
                    except KeyError:
                        self.__habits[hab_type].append(self.__habit_types[hab_type](habit["name"], habit["completed"]))
            return True
        except FileNotFoundError:
            return False