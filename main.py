class LocalContextExercise:
    def greet(self):
        return "🌐 Welcome to Local Context Exercise! Learn about local and global variables."

    def demonstrate_local(self):
        print("\n--- Local Variable Example ---")
        def local_example():
            local_var = "I am local to this function"
            print(local_var)
        local_example()
        try:
            print(local_var)  # Ye error dega
        except NameError:
            print("❌ local_var is not accessible outside the function (local scope)")

    def demonstrate_global(self):
        print("\n--- Global Variable Example ---")
        global global_var
        global_var = "I am global"
        def access_global():
            print(global_var)  # Ye accessible hai
        access_global()
        print(f"✅ global_var is also accessible outside the function: {global_var}")


def main():
    exercise = LocalContextExercise()
    print(exercise.greet())

    while True:
        print("\n=== Local Context Exercise Menu ===")
        print("1. Show Local Variable Example")
        print("2. Show Global Variable Example")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            exercise.demonstrate_local()

        elif choice == "2":
            exercise.demonstrate_global()

        elif choice == "3":
            print("Goodbye! 🌐")
            break

        else:
            print("❌ Invalid choice, try again.")


if __name__ == "__main__":
    main()

