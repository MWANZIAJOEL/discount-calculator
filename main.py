def calculate_discount(price, discount_percent):
    """
    Returns the final price after applying the discount if it's >= 20%.
    Otherwise returns the original price.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return round(final_price, 2)
    return round(price, 2)


def main():
    try:
        price = float(input("Enter the original price: "))
        discount = float(input("Enter the discount percentage: "))

        final = calculate_discount(price, discount)

        if discount >= 20:
            print(f"Final price after {discount}% discount: {final}")
        else:
            print(f"No discount applied. Original price: {final}")

    except ValueError:
        print("Invalid input. Please enter numeric values for price and discount.")


if __name__ == "__main__":
    main()
