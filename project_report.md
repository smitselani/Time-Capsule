# Mini Project 4: Time Capsule — Letters to Your Future Self

## Objective
Create a menu-driven Python application that saves messages with unlock dates and reveals each message only when its unlock date arrives.

## Concepts applied
- `Capsule` class with title, message, and unlock date
- List of capsule objects
- Dictionaries for JSON serialization and loading
- `while` loop and `if-elif-else` menu
- `datetime` date parsing and comparison
- File handling with JSON
- Exception handling for invalid dates, malformed data, and missing files

## Functional behavior
1. Create a capsule and validate its title, duplicate title, message, and date.
2. List all capsules with unlock date and Locked/Ready status only.
3. Open a capsule: show its message only if today's date is on or after the unlock date; otherwise show days remaining.
4. Display the nearest future locked capsule.
5. Save on exit and load on startup.

## Testing checklist
- Empty title and empty message
- Duplicate title (including different capitalization)
- Correct date format and invalid date format
- Past date rejection
- Today's date as unlock date
- Future date remains locked after restarting
- Missing `capsules.json`
- All capsules ready / no locked capsules

## Limitation
The lock is enforced only by the application. The JSON file contains readable messages, so do not store private information.
