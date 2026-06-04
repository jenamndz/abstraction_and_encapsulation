from car import Car

def main():
    my_car = Car(2024, "Toyota")

    print("Accelerating:")
    for i in range(5):
        my_car.accelerate()
        print(f"Current Speed: {my_car.get_speed()} mph")

    print("\nBraking:")
    for i in range(5):
        my_car.brake()
        print(f"Current Speed: {my_car.get_speed()} mph")


if __name__ == "__main__":
    main()