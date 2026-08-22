"""
Nutritional Information and Health Insights Module for Indian Food Classification AI
Provides comprehensive macro-nutritional breakdown and health recommendations for each food class.
"""

NUTRITION_DATA = {
    "Burger": {
        "calories": 295,
        "protein": 12.0,
        "carbs": 32.0,
        "fats": 14.0,
        "fiber": 2.0,
        "health_tip": "High in carbohydrates and fats. Consider opting for whole-grain buns and fresh vegetable toppings for a balanced meal."
    },
    "Butter Naan": {
        "calories": 310,
        "protein": 8.0,
        "carbs": 45.0,
        "fats": 11.0,
        "fiber": 2.0,
        "health_tip": "Rich in refined flour and carbs. Best enjoyed paired with protein-rich lentil dal or paneer curries."
    },
    "Chai": {
        "calories": 90,
        "protein": 3.0,
        "carbs": 12.0,
        "fats": 3.5,
        "fiber": 0.0,
        "health_tip": "Cardamom and ginger spiced tea provides antioxidant benefits. Watch out for added refined sugar intake."
    },
    "Chapati": {
        "calories": 104,
        "protein": 3.1,
        "carbs": 18.0,
        "fats": 3.7,
        "fiber": 2.8,
        "health_tip": "Excellent source of complex carbohydrates and dietary fiber. Whole wheat chapati supports healthy digestion."
    },
    "Chole Bhature": {
        "calories": 450,
        "protein": 14.0,
        "carbs": 55.0,
        "fats": 20.0,
        "fiber": 7.0,
        "health_tip": "Chickpeas (Chole) supply abundant plant protein and fiber. The deep-fried Bhatura makes it calorie-dense."
    },
    "Dal Makhani": {
        "calories": 320,
        "protein": 12.0,
        "carbs": 28.0,
        "fats": 18.0,
        "fiber": 6.0,
        "health_tip": "Black lentils and kidney beans offer iron and plant protein. Rich in butter and cream—enjoy in moderation."
    },
    "Dhokla": {
        "calories": 160,
        "protein": 6.0,
        "carbs": 26.0,
        "fats": 3.5,
        "fiber": 3.0,
        "health_tip": "Steamed and fermented gram flour dish. Low in fat, easy to digest, and rich in beneficial probiotics."
    },
    "Fried Rice": {
        "calories": 250,
        "protein": 5.0,
        "carbs": 42.0,
        "fats": 7.0,
        "fiber": 2.0,
        "health_tip": "Good energy source. Adding extra veggies or switching to brown rice enhances fiber and nutrient density."
    },
    "Idli": {
        "calories": 58,
        "protein": 2.0,
        "carbs": 12.0,
        "fats": 0.4,
        "fiber": 1.5,
        "health_tip": "Steamed rice and lentil cakes. Virtually fat-free, easily digestible, and an ideal fermented breakfast choice."
    },
    "Jalebi": {
        "calories": 300,
        "protein": 2.0,
        "carbs": 56.0,
        "fats": 8.0,
        "fiber": 0.5,
        "health_tip": "High-sugar traditional sweet treat. Best enjoyed in moderation as an occasional dessert."
    },
    "Kaathi Rolls": {
        "calories": 360,
        "protein": 15.0,
        "carbs": 38.0,
        "fats": 16.0,
        "fiber": 3.0,
        "health_tip": "Provides balanced protein when filled with paneer or chicken alongside fresh crunchy veggies inside a flatbread wrap."
    },
    "Kadai Paneer": {
        "calories": 280,
        "protein": 14.0,
        "carbs": 10.0,
        "fats": 21.0,
        "fiber": 2.5,
        "health_tip": "High in milk protein and calcium from cottage cheese (Paneer), enriched with antioxidant-rich bell peppers."
    },
    "Kulfi": {
        "calories": 210,
        "protein": 5.0,
        "carbs": 24.0,
        "fats": 11.0,
        "fiber": 0.5,
        "health_tip": "Traditional dense dairy dessert rich in calcium and healthy fats from added pistachios and almonds."
    },
    "Masala Dosa": {
        "calories": 300,
        "protein": 6.0,
        "carbs": 48.0,
        "fats": 9.0,
        "fiber": 4.0,
        "health_tip": "Fermented rice and black gram crepe filled with spiced potatoes. Pair with lentil-rich Sambhar for balanced protein."
    },
    "Momos": {
        "calories": 180,
        "protein": 7.0,
        "carbs": 28.0,
        "fats": 4.0,
        "fiber": 1.8,
        "health_tip": "Steamed dumplings stuffed with vegetables or meat. Lower in fat compared to deep-fried snacks."
    },
    "Paani Puri": {
        "calories": 140,
        "protein": 2.5,
        "carbs": 22.0,
        "fats": 5.0,
        "fiber": 2.0,
        "health_tip": "Crispy puffed puris filled with spicy mint water and sprouts. A popular, low-calorie flavorful snack."
    },
    "Pakode": {
        "calories": 270,
        "protein": 5.0,
        "carbs": 25.0,
        "fats": 17.0,
        "fiber": 3.0,
        "health_tip": "Crispy gram-flour fried vegetable fritters. Great comfort snack—control portion sizes to manage fat intake."
    },
    "Pav Bhaji": {
        "calories": 400,
        "protein": 9.0,
        "carbs": 58.0,
        "fats": 15.0,
        "fiber": 6.0,
        "health_tip": "Spiced mashed vegetable curry packed with tomatoes, peas, and potatoes. High in dietary fiber and essential vitamins."
    },
    "Pizza": {
        "calories": 285,
        "protein": 11.0,
        "carbs": 34.0,
        "fats": 12.0,
        "fiber": 2.2,
        "health_tip": "Offers dietary calcium from cheese and carbs from crust. Choose thin-crust and vegetable toppings for maximum nutrition."
    },
    "Samosa": {
        "calories": 262,
        "protein": 4.5,
        "carbs": 32.0,
        "fats": 13.0,
        "fiber": 2.5,
        "health_tip": "Classic crispy fried pastry stuffed with spiced potato filling. Provides quick energy; pair with mint or coriander chutney."
    }
}

DEFAULT_NUTRITION = {
    "calories": 250,
    "protein": 5.0,
    "carbs": 30.0,
    "fats": 10.0,
    "fiber": 2.0,
    "health_tip": "Enjoy a balanced diet with a mix of complex carbohydrates, lean protein, healthy fats, and fresh vegetables."
}

def get_nutrition_info(food_name: str) -> dict:
    """
    Retrieve nutritional information for a given food name.
    """
    for key, data in NUTRITION_DATA.items():
        if key.lower() in food_name.lower():
            return {
                "food_name": key,
                **data
            }
    return {
        "food_name": food_name,
        **DEFAULT_NUTRITION
    }
