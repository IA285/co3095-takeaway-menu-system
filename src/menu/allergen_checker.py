from enum import Enum
from src.menu.exceptions import UnsafeDietaryINPUTError

class SafetyStatus(Enum):
    SAFE = "SAFE"
    ALLERGY_BLOCK = "ALLERGY_BLOCK"
    HIGH_RISK_CROSS_CONTAMINATION = "HIGH_RISK_CROSS_CONTAMINATION"


def check_allergen_and_diet_risk(
    dish_ingredients: list,
    kitchen_station: str,
    customer_allergens: list,
    diet_type: str = "NONE",
    is_halal_certified: bool = True,
    has_vegan_barrier: bool = False,
) -> SafetyStatus:
    if not dish_ingredients:
        raise UnsafeDietaryINPUTError("List cannot be empty for Dish Ingredients.")

    ingredients_normalised = {str(item).strip().lower() for item in dish_ingredients}
    allergens_normalised = {str(a).strip().lower() for a in (customer_allergens or [])}
    station = str(kitchen_station).strip().upper()
    diet = str(diet_type).strip().upper()


    #1-check for direct allergen
    for allergen in allergens_normalised:
        if allergen in ingredients_normalised:
            return SafetyStatus.ALLERGY_BLOCK

    #2-check for cross-contamination
    if station == "SHARED_FRYER" and ("gluten" in allergens_normalised or "shellfish" in allergens_normalised or "nuts" in allergens_normalised):
        return SafetyStatus.HIGH_RISK_CROSS_CONTAMINATION


    #3-Vegan Check (STRICT)
    if diet == "VEGAN":
        non_vegan_items = {"meat", "beef", "chicken", "pork", "fish", "dairy", "milk", "cheese", "eggs", "honey", "gelatin"}
        if ingredients_normalised.intersection(non_vegan_items):
            return SafetyStatus.ALLERGY_BLOCK
        if station == "SHARED_GRILL" and not has_vegan_barrier:
            return SafetyStatus.HIGH_RISK_CROSS_CONTAMINATION

    #4-Halal Check (STRICT)
    elif diet == "HALAL":
        haram_items = {"pork", "bacon", "ham", "alcohol", "wine", "gelatin"}
        if ingredients_normalised.intersection(haram_items):
            return SafetyStatus.ALLERGY_BLOCK
        meat_items = {"meat", "beef", "chicken", "lamb"}
        if ingredients_normalised.intersection(meat_items) and not is_halal_certified:
            return SafetyStatus.ALLERGY_BLOCK


    return SafetyStatus.SAFE