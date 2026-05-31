# heading
print("Welcome to this page where you can choose our workout plans for yourself.")
print("We have varieties of workout for full body from basic to advance")

# USER INFO

print("LET US KNOW ABOUT YOU:-")
name = input("Your name : ")
age = int(input("Your age : "))

# user workout place
print("WORKOUT PLACE:-")
print("tell us where you do your workout:\n"\
      "1. Home\n"\
      "2. Gym")
workoutplace = int(input("select place: "))

# home workout

if workoutplace == 1:
    print("Home workout is a very good and pocket-friendly choice for beginners.You can achieve a strong and a gym-ready body from home.")
    print(["OUR ADVICE:but we suggest if can you can afford gym you should join one."])
    print("which part you wanna train today:-\n"\
          "1. Upper body\n" \
          "2. Abs\n" \
          "3. Legs")
    bodypart = int(input("select: "))
    if bodypart == 1:
        print("1. Push-ups = 3 x 15\n" \
              "2. Diamond push-ups = 3 x 10\n" \
              "3. Wide push-ups = 3 x 10\n" \
              "4. Triceps dips = 3 x 10\n" \
              "5. (advance)Archer push-ups = 3 x 10\n" \
              "6. if you have a bag then do = 3 x 10")
    elif bodypart == 2:
        print("1. Crunches = 3 x 15\n" \
              "2. Russian twister = 3 x 15\n" \
              "3. Legs raises = 3 x 10(each legs\n" \
              "4. plank = 1 minutes" )
    elif bodypart == 3:
        print("1. Squats = 3 x 15\n" \
              "2. Lunges = 3 x 15\n" \
              "3. Glute bridge = 3 x 10\n" \
              "4. Calf raises = 3 x 20")
    else:
        print("invalid funtion")

# Gym work

elif workoutplace == 2:
    print("GOOD! Gym is a best option for you to achieve your dream physique.")
    print("which part you wanna train today:-\n"\
          "1. Arms\n" \
          "2. Chest\n" \
          "3. Abs\n" \
          "4. Legs")
    bodypart2 = int(input("select: "))
    if bodypart2 == 1:
        print("1. Bicep curls = 3 x 15\n" \
              "2. Hammer curls = 3 x 10\n" \
              "3. Cable pushdown = 3 x 15\n" \
              "4. Over-head dumbell extension = 3 x 10")
    elif bodypart2 == 2:
        print("1. Bench press = 3 x 15\n" \
              "2. Incline barbell bench press = 3 x 15\n" \
              "3. Flat bench press = 3 x 10-12\n" \
              "4. Decline bench press = 3 x 10-12")
    elif bodypart2 == 3:
        print("1. Cable crunches = 3 x 15\n" \
              "2. Russian twist = 3 x 10-13\n" \
              "3. Ab wheel roll-out = 3 x 8-10" \
              "4. Plank = 1-1:30 minutes")
    elif bodypart2 == 4:
        print("1. Leg press = 3 x 12-15\n" \
              "2. Legs extension = 3 x 12-15\n" \
              "3. Seated leg curls = 3 x 8-10\n" \
              "4. Calves raises = 3 x 15-20")
    else :
        print("invalid funtion")
else:
    print("invalid option")
    
print("Make sure to do stretching after every workout.\n" \
"-------------------------------")
print("THANKS FOR VISITING",name,"keep doing your best.")
print("Are you satisfied with our workout plans:\n" \
"1. Yes\n" \
"2. No")
feedback = int(input("Are you satisfied with our workout plans:"))

if feedback == 1:
    print("THANKS! WE WILL ALWAYS KEEP DOING OUR BEST.")
elif feedback == 2:
    print("THANKS FOR YOUR FEEDBACK! WE WILL TRY OUR BEST TO IMPROVE YOUR EXPERIENCE.")
else :
    print("invalid")