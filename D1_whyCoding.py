# music_coding_importance.py
# Author: Denish Pradhan
# Purpose: Show how coding and automation can empower your music career

def in_terms_of_earnings():
    """Shows how coding connects to financial growth."""
    return (
        "💰 Coding can help you automate income — "
        "build plugins, sell tools, or freelance online.\n"
        "It’s a gateway to both creativity and financial freedom."
    )

def in_terms_of_tech():
    """Shows how coding connects to modern technology."""
    return (
        "🧠 Coding is how you speak to technology. "
        "Everything from DAWs to mobile apps runs on code.\n"
        "Knowing it makes you future-proof."
    )

def in_terms_of_technical_musician():
    """Shows how coding connects to being a tech-powered musician."""
    return (
        "🎵 Coding lets you build your own music tools — "
        "custom VSTs, MIDI controllers, or smart lighting for performances.\n"
        "It makes your music setup truly yours."
    )

def main():
    print("🎧 Why Learn Coding as a Musician?")
    print("1) Earnings 💰")
    print("2) Technology 🧠")
    print("3) Technical Musician 🎵")

    try:
        choice = int(input("Enter your choice (1-3): ").strip())
    except ValueError:
        print("⚠️ Invalid input — please enter 1, 2, or 3.")
        return

    options = {1: in_terms_of_earnings, 2: in_terms_of_tech, 3: in_terms_of_technical_musician}
    print("\n" + options.get(choice, lambda: "Invalid choice. Try again.")())

if __name__ == "__main__":
    main()
