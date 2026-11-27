import random

# 1. Database of dishes
dishes = {
    "Breakfast": [
        "Poha", "Upma", "Idli", "Dosa", "Paratha",
        "Sandwich", "Puri Bhaji", "Bread Butter",
        "Misal Pav", "Cornflakes"
    ],

    "Lunch": [
        "Dal Rice", "Paneer Masala", "Veg Pulao",
        "Chole Bhature", "Rajma Rice", "Mix Veg",
        "Aloo Gobi", "Veg Biryani", "Dal Khichdi",
        "Pav Bhaji"
    ],

    "Dinner": [
        "Chapati Bhaji", "Jeera Rice", "Palak Paneer",
        "Veg Fried Rice", "Dal Tadka", "Pav Usal",
        "Matar Paneer", "Veg Kofta", "Masala Dosa",
        "Kadhi Rice"
    ]
}

# 2. Premium dishes for Sunday
premium_dishes = [
    "Special Thali",
    "Paneer Tikka",
    "Veg Biryani",
    "Pav Bhaji",
    "Shahi Paneer"
]

# 3. Create voting dictionary
votes = {}

for meal in dishes:
    for dish in dishes[meal]:
        votes[dish] = 0

# 4. Create feedback list
feedback_list = []

# 5. Student voting and feedback system
print("===== HOSTEL MESS MENU PLANNER =====")

while True:

    print("\n1. Vote for favourite dish")
    print("2. Add Feedback")
    print("3. Finish and Generate Menu")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":

        print("\n===== AVAILABLE DISHES =====")

        for meal in dishes:
            print("\n" + meal + ":")

            for dish in dishes[meal]:
                print("-", dish)

        selected = input(
            "\nEnter your favourite dish: "
        ).strip().lower()

        matched_dish = None

        for dish in votes:

            if dish.lower() == selected:
                matched_dish = dish
                break

        if matched_dish is not None:

            votes[matched_dish] += 1
            print("Your vote has been recorded!")

        else:
            print("Invalid dish! Please try again.")

    elif choice == "2":

        print("\n===== ADD YOUR FEEDBACK =====")

        feedback = input(
            "Enter your feedback about hostel food: "
        ).strip()

        if feedback:
            feedback_list.append(feedback)
            print("Thank you! Your feedback has been saved.")

        else:
            print("Feedback cannot be empty.")

    elif choice == "3":

        print("\nGenerating weekly menu...")
        break

    else:
        print("Invalid choice! Enter 1, 2 or 3.")

# 6. Function to rank dishes according to votes
def get_ranked_dishes(meal):

    ranked_dishes = []

    for dish in dishes[meal]:

        if votes[dish] > 0:
            ranked_dishes.append(dish)

    # Randomly decide the order when votes are tied
    random.shuffle(ranked_dishes)

    # Highest votes come first
    ranked_dishes.sort(
        key=lambda dish: votes[dish],
        reverse=True
    )

    return ranked_dishes

# 7. Rank dishes separately for each meal
ranked_menu = {}

for meal in dishes:

    ranked_menu[meal] = get_ranked_dishes(meal)

# 8. Generate the 7-day weekly menu
days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

weekly_menu = {}

for index, day in enumerate(days):

    weekly_menu[day] = {}

    for meal in dishes:

        if index < len(ranked_menu[meal]):

            weekly_menu[day][meal] = (
                ranked_menu[meal][index]
            )

        else:

            weekly_menu[day][meal] = "No voted dish"

# 9. Display the weekly menu
print("\n")
print("=" * 85)
print("                  HOSTEL MESS WEEKLY MENU")
print("=" * 85)

print(
    f"{'Day':<15}"
    f"{'Breakfast':<22}"
    f"{'Lunch':<22}"
    f"{'Dinner':<22}"
)

print("-" * 85)

for day in days:

    print(
        f"{day:<15}"
        f"{weekly_menu[day]['Breakfast']:<22}"
        f"{weekly_menu[day]['Lunch']:<22}"
        f"{weekly_menu[day]['Dinner']:<22}"
    )

print("=" * 85)

# 10. Special Sunday dish
special_sunday = random.choice(premium_dishes)

print("\n===== SPECIAL SUNDAY DISH =====")
print("Today's special dish is:", special_sunday)

# 11. Display voting results
print("\n===== STUDENT VOTING RESULTS =====")

for meal in dishes:

    print("\n" + meal + ":")

    for dish in ranked_menu[meal]:

        print(
            f"{dish:<20} Votes: {votes[dish]}"
        )

# 12. Display student feedback
print("\n===== STUDENT FEEDBACK =====")

if feedback_list:

    for number, feedback in enumerate(
        feedback_list, start=1
    ):

        print(f"{number}. {feedback}")

else:

    print("No feedback received.")

print("\nThank you for using Hostel Mess Menu Planner!")
