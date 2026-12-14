workout_name = input("Workout name: ")
exercise_count = int(input("How many exercises: "))
exercises = []


for index in range(exercise_count):
  exercise_name = input("Exercise name: ")
  exercise_sets = int(input("exercise sets: "))
  sets = []
  for index in range(exercise_sets):
    #Reps
    print(f"enter {index+1} set's reps")
    set_reps= int(input("reps: "))
    
    #Weight 
    print(f"enter {index+1} set's weight")
    set_weight= float(input("weight: "))
    
    new_set = {
      "reps": set_reps,
      "weight": set_weight
    }
    sets.append(new_set)

  exercise = {
    "name": exercise_name,
    "sets": sets
  }

  exercises.append(exercise)

print(f"Workout: {workout_name}")
for index in range(exercise_count):
  print(f"Exercise: {exercises[index]["name"]}")
  for set_index in range(len(exercises[index]["sets"])):
    current_set = exercises[index]["sets"][set_index]
    print(f"{current_set['reps']} reps x {current_set['weight']} kg")

    