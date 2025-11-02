from prac_06.car import Car


def main():
    """Test code using car class."""
    my_car = Car(180, "Car")
    my_car.drive(30)
    print(f"Car has fuel: {my_car.fuel}")
    print(my_car)

    my_limo = Car(100, "Limo")
    my_limo.add_fuel(20)
    print(f"Limo has fuel: {my_limo.fuel}")
    my_limo.drive(115)
    print(my_limo)


main()
