def get_meal_plan(goal):
    """
    Returns a meal plan based on the user's fitness goal.
    """

    meal_plans = {

        "Weight Loss": {

            "Breakfast": [
                "Oats with Milk",
                "Boiled Eggs",
                "Apple"
            ],

            "Lunch": [
                "Brown Rice",
                "Dal",
                "Vegetable Salad"
            ],

            "Snack": [
                "Green Tea",
                "Almonds"
            ],

            "Dinner": [
                "Grilled Paneer",
                "Vegetables"
            ]
        },

        "Maintain Weight": {

            "Breakfast": [
                "Idli",
                "Sambar",
                "Banana"
            ],

            "Lunch": [
                "Rice",
                "Dal",
                "Vegetable Curry"
            ],

            "Snack": [
                "Fruit Bowl"
            ],

            "Dinner": [
                "Chapati",
                "Paneer Curry"
            ]
        },

        "Weight Gain": {

            "Breakfast": [
                "Peanut Butter Sandwich",
                "Milk",
                "Banana"
            ],

            "Lunch": [
                "Rice",
                "Chicken/Paneer",
                "Dal"
            ],

            "Snack": [
                "Dry Fruits",
                "Banana Shake"
            ],

            "Dinner": [
                "Chapati",
                "Eggs/Paneer",
                "Rice"
            ]
        }

    }

    return meal_plans.get(goal)