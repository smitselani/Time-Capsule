"""Time Capsule application logic and file handling."""

from datetime import date, datetime
from pathlib import Path
import json

DATA_FILE = "capsules.json"
DATE_FORMAT = "%d-%m-%Y"

class Capsule:
    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def is_ready(self, today=None):
        today = today or date.today()
        return today >= self.unlock_date

    def to_dictionary(self):
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT)
        }

    @classmethod
    def from_dictionary(cls, data):
        unlock_date = datetime.strptime(data["unlock_date"], DATE_FORMAT).date()
        return cls(data["title"], data["message"], unlock_date)


class TimeCapsuleManager:
    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.capsules = []  # list of Capsule objects

    def create_capsule(self, title, message, unlock_text):
        if not title:
            print("Title cannot be empty.")
            return False
        if not message:
            print("Message cannot be empty.")
            return False
        for capsule in self.capsules:
            if capsule.title.casefold() == title.casefold():
                print("A capsule with that title already exists.")
                return False
        try:
            unlock_date = datetime.strptime(unlock_text, DATE_FORMAT).date()
        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY.")
            return False
        if unlock_date < date.today():
            print("Unlock date cannot be in the past.")
            return False

        self.capsules.append(Capsule(title, message, unlock_date))
        print("Capsule sealed.")
        return True

    def view_all_capsules(self):
        if not self.capsules:
            print("No capsules saved yet.")
            return
        print("\nTitle                          Unlock date   Status")
        print("-" * 62)
        for capsule in self.capsules:
            status = "Ready" if capsule.is_ready() else "Locked"
            print(f"{capsule.title[:28]:<30} {capsule.unlock_date.strftime(DATE_FORMAT):<13} {status}")

    def find_capsule(self, title):
        for capsule in self.capsules:
            if capsule.title.casefold() == title.casefold():
                return capsule
        return None

    def open_capsule(self, title):
        capsule = self.find_capsule(title)
        if capsule is None:
            print("Capsule not found.")
            return
        today = date.today()
        if not capsule.is_ready(today):
            days_left = (capsule.unlock_date - today).days
            print(f"This capsule is locked. Come back in {days_left} days.")
        else:
            print(f"\n===== {capsule.title} =====")
            print(capsule.message)

    def show_next_capsule(self):
        locked = [capsule for capsule in self.capsules if not capsule.is_ready()]
        if not locked:
            print("There are no locked capsules.")
            return
        next_capsule = min(locked, key=lambda capsule: capsule.unlock_date)
        days_left = (next_capsule.unlock_date - date.today()).days
        print(f"Next capsule: {next_capsule.title}")
        print(f"Unlock date: {next_capsule.unlock_date.strftime(DATE_FORMAT)}")
        print(f"Days remaining: {days_left}")

    def save_capsules(self):
        try:
            data = [capsule.to_dictionary() for capsule in self.capsules]
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            print(f"Saved {len(self.capsules)} capsule(s).")
        except OSError as error:
            print(f"Could not save capsules: {error}")

    def load_capsules(self):
        path = Path(self.filename)
        if not path.exists():
            print(f"No saved capsule file found ({self.filename}). Starting fresh.")
            return
        try:
            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Capsule file must contain a list.")
            loaded = []
            for item in data:
                if not isinstance(item, dict):
                    print("Skipping an invalid capsule record.")
                    continue
                try:
                    capsule = Capsule.from_dictionary(item)
                    if capsule.title and capsule.message:
                        loaded.append(capsule)
                except (KeyError, TypeError, ValueError):
                    print("Skipping an invalid capsule record.")
            self.capsules = loaded
            print(f"Loaded {len(self.capsules)} capsule(s).")
        except (OSError, json.JSONDecodeError, ValueError) as error:
            print(f"Could not load capsule file: {error}")
