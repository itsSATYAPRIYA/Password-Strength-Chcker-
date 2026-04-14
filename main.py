from strength import check_password_strength

def main():
    password = input("Enter your password: ")

    result = check_password_strength(password)

    print("\n--- Password Analysis ---")
    print(f"Length: {result['length']}")
    print(f"Entropy: {result['entropy']} bits")
    print(f"Strength: {result['strength']}")

    if result["suggestions"]:
        print("\nSuggestions to improve:")
        for s in result["suggestions"]:
            print("- " + s)
    else:
        print("\nGreat! Your password is strong.")

if __name__ == "__main__":
    main()