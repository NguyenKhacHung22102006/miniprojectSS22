import logging

# Cấu hình logging
logging.basicConfig(
    level=logging.INFO,  # Sửa từ WARNING -> INFO
    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)
def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở"""
    logger.info(f"Calculating shipping for {method}, distance = {distance} km")
    #  Clean Code: raise exception
    if distance <= 0:
        raise ValueError("Distance must be positive")

    # Xác định base rate
    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000

    # Fix logic
    if distance >= 20:
        base_rate += 10000

    logger.debug(f"Base rate after calculation: {base_rate}")
    return base_rate


def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính tổng chi phí vận chuyển"""

    if weight < 0:
        raise ValueError("Weight must be non-negative")

    base_rate = get_shipping_rate(method, distance)

    total_cost = base_rate + (weight * 2000)

    logger.info(f"Final shipping cost = {total_cost}")
    return total_cost


if __name__ == "__main__":
    try:
        calculate_final_shipping(3.5, 25, "express")
        calculate_final_shipping(2.0, -5, "standard")
    except ValueError as e:
        logger.error(f"Error: {e}")