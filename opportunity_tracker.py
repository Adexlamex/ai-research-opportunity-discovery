
import json
import csv
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("opportunities.json")


def load_opportunities():
    """Load saved research opportunities."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_opportunities(opportunities):
    """Save opportunities to local JSON storage."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(opportunities, file, indent=4)


def add_opportunity():
    """Add a new scholarship or research opportunity."""
    opportunity = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "title": input("Opportunity title: ").strip(),
        "university": input("University or institution: ").strip(),
        "country": input("Country: ").strip(),
        "research_area": input("Research area: ").strip(),
        "funding": input("Funding details: ").strip(),
        "deadline": input("Application deadline (YYYY-MM-DD): ").strip(),
        "application_url": input("Application URL: ").strip(),
        "status": "Not applied",
        "date_added": datetime.now().strftime("%Y-%m-%d")
    }

    if not opportunity["title"] or not opportunity["university"]:
        print("Title and institution are required.")
        return

    opportunities = load_opportunities()
    opportunities.append(opportunity)
    save_opportunities(opportunities)

    print("\nOpportunity saved successfully!")


def list_opportunities():
    """Display all saved opportunities."""
    opportunities = load_opportunities()

    if not opportunities:
        print("\nNo opportunities found.")
        return

    for item in opportunities:
        print("\n" + "=" * 50)
        print(f"Title: {item['title']}")
        print(f"Institution: {item['university']}")
        print(f"Country: {item['country']}")
        print(f"Research area: {item['research_area']}")
        print(f"Funding: {item['funding']}")
        print(f"Deadline: {item['deadline']}")
        print(f"Status: {item['status']}")
        print(f"Application: {item['application_url']}")


def search_opportunities():
    """Search opportunities by title, institution or research area."""
    opportunities = load_opportunities()
    keyword = input("Enter search keyword: ").strip().lower()

    results = [
        item for item in opportunities
        if keyword in " ".join([
            item["title"],
            item["university"],
            item["country"],
            item["research_area"]
        ]).lower()
    ]

    if not results:
        print("\nNo matching opportunities found.")
        return

    for item in results:
        print(
            f"\n{item['title']} | {item['university']} "
            f"| {item['country']} | {item['deadline']}"
        )


def update_status():
    """Update the application status of an opportunity."""
    opportunities = load_opportunities()
    list_opportunities()

    title = input("\nEnter the exact opportunity title: ").strip()

    for item in opportunities:
        if item["title"].lower() == title.lower():
            print("1. Not applied")
            print("2. Preparing application")
            print("3. Applied")
            print("4. Interview")
            print("5. Unsuccessful")
            print("6. Successful")

            statuses = {
                "1": "Not applied",
                "2": "Preparing application",
                "3": "Applied",
                "4": "Interview",
                "5": "Unsuccessful",
                "6": "Successful"
            }

            choice = input("Select new status: ")
            if choice in statuses:
                item["status"] = statuses[choice]
                save_opportunities(opportunities)
                print("Application status updated!")
            else:
                print("Invalid selection.")
            return

    print("Opportunity not found.")


def export_to_csv():
    """Export saved opportunities to a CSV spreadsheet."""
    opportunities = load_opportunities()

    if not opportunities:
        print("Nothing to export.")
        return

    filename = "research_opportunities.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=opportunities[0].keys())
        writer.writeheader()
        writer.writerows(opportunities)

    print(f"Export completed: {filename}")


def main():
    while True:
        print("\n===== RESEARCH OPPORTUNITY TRACKER =====")
        print("1. Add opportunity")
        print("2. View all opportunities")
        print("3. Search opportunities")
        print("4. Update application status")
        print("5. Export opportunities to CSV")
        print("6. Exit")

        choice = input("\nChoose an option: ").strip()

        actions = {
            "1": add_opportunity,
            "2": list_opportunities,
            "3": search_opportunities,
            "4": update_status,
            "5": export_to_csv
        }

        if choice == "6":
            print("Goodbye!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
