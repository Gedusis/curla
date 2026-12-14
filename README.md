# Curla

Make every rep count.

A workout tracker I am building while learning Python, backend development,
and React with TypeScript. This repository records the project and my
learning progress through small, incremental commits.

## Current version

The current version is a Python console application. It collects one workout
with multiple exercises. Each exercise contains its own sets, reps, and weight.
The program displays a workout summary after data entry.

## Learning progress

- [x] Read text and numeric user input.
- [x] Use loops, lists, and dictionaries.
- [x] Collect multiple exercises in one workout.
- [x] Record separate reps and weight for each set.
- [x] Display the workout and its exercises and sets.
- [x] Repeat a sample run using prepared input data.
- [ ] Create a FastAPI server.
- [ ] Add workout API endpoints.
- [ ] Save workouts to a database.
- [ ] Connect the backend to a web interface.

## Run locally

The current version was checked with Python 3.14 and uses the standard library.

From the repository root:

```powershell
python .\backend\main.py
```

## Sample run

The sample input file contains a workout with two exercises and three sets.
Run it from the repository root in PowerShell:

```powershell
Get-Content .\backend\test-input.txt | python .\backend\main.py
```

## Project structure

```text
curla/
  backend/
    main.py          Console application
    test-input.txt   Sample input for a repeatable run
  .gitignore
  README.md
```

## Next step

Start a small FastAPI server and receive its first response in a browser.
