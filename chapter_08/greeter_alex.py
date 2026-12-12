def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()


def main():
    # List that will hold every formatted name entered during the session
    all_names = []

    while True:
        print("\nPlease tell me your name:")
        print("(enter 'q' at any time to quit)")

        f_name = input("First name: ")
        if f_name == 'q':
            break

        l_name = input("Last name: ")
        if l_name == 'q':
            break

        formatted_name = get_formatted_name(f_name, l_name)
        # Store the formatted name in the running list
        all_names.append(formatted_name)
        print(f"\nHello, {formatted_name}!")

        print(f"All names entered so far: {all_names}")

    # When the user quits, show the complete list of names collected
    print("\n--- All names entered this session ---")
    for name in all_names:
        print(name)


if __name__ == "__main__":
    main()
