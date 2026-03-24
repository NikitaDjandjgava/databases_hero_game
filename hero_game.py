from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


def connect_db():
    """
    Connect to local MongoDB and return:
    client, database, collection
    """
    client = MongoClient("mongodb://localhost:27017/")
    db = client["superhero_game"]
    collection = db["superheroes"]
    return client, db, collection


def add_superhero(collection):
    print("\n--- Add a Wizard ---")
    name = input("Enter wizard name: ").strip()
    magic = input("Enter the wizard's magic type:\n1.Fire\n2.Ice\n3.Lightning\n4.Earth\n5.Darkness\n6.Light\n7.Straight Hands (physical)\n").strip()
    team = input("Enter wizard school: ").strip()

    try:
        wisdom = int(input("Enter their wisdom (0-100): ").strip())
        if not 0 <= wisdom <= 100:
            print("Wisdom must be a number between 0 and 100.")
            return
    except ValueError:
        print("Wisdom must be a whole number.")
        return
    magic_types = ["Fire", "Ice", "Lightning", "Earth", "Darkness", "Light", "Straight Hands (physical)"]
    swicth = {
        "1": "Fire",
        "2": "Ice",
        "3": "Lightning",
        "4": "Earth",
        "5": "Darkness",
        "6": "Light",   
        "7": "Straight Hands (physical)"
    }
    if magic in swicth:        
        magic = swicth[magic]
    
    elif magic not in magic_types:
        print("Invalid magic type. Please choose from the list.")
        return
    
    print(f"\nEnrolling wizard '{name}' with magic type '{magic}', wisdom {wisdom}, and school '{team}'\n")

    superhero = {
        "name": name,
        "magic": magic,
        "wisdom": wisdom,
        "school": team
    }

    result = collection.insert_one(superhero)
    print(f"Wizard added with magical number(id): {result.inserted_id}")


def list_superheroes(collection):
    print("\n--- All Wizards ---")
    heroes = list(collection.find({}, {"_id": 0}))

    if not heroes:
        print("No wizards found.")
        return

    for hero in heroes:
        print(
            f"Name: {hero['name']}, "
            f"Magic: {hero['magic']}, "
            f"Wisdom: {hero['wisdom']}, "
            f"School: {hero['school']}"
        )


def get_hero_by_name(collection, prompt_text):
    name = input(prompt_text).strip()
    hero = collection.find_one({"name": name})

    if not hero:
        print(f"Wizard '{name}' not found.")
        return None

    return hero


def battle_superheroes(collection):
    print("\n--- Battle Wizards ---")
    hero1 = get_hero_by_name(collection, "Enter first wizard name: ")
    if not hero1:
        return

    hero2 = get_hero_by_name(collection, "Enter second wizard name: ")
    if not hero2:
        return

    print(f"\nThe wizards pick up their wands and prepare for battle.\nThey circle around the arena, trying to guess what magic their opponent could be using.\nThe tension is palpable as they stare each other down, waiting for the perfect moment to strike.\nSuddenly, they both cast their spells at the same time, and the battle begins!")

    print(f"\n{hero1['name']} (Wisdom: {hero1['wisdom']}) (Magic: {hero1['magic']}) vs "
          f"{hero2['name']} (Wisdom: {hero2['wisdom']}) (Magic: {hero2['magic']})")

    strengths = {
        "Fire": ["Ice"],
        "Ice": ["Lightning"],
        "Lightning": ["Earth"],
        "Earth": ["Fire"],
        "Darkness": ["Fire", "Ice", "Lightning", "Earth"],
        "Light": ["Darkness"],
        "Straight Hands (physical)": []
    }

    hero1_wisdom = hero1["wisdom"]
    hero2_wisdom = hero2["wisdom"]

    hero1_magic = hero1["magic"]
    hero2_magic = hero2["magic"]

    if hero2_magic in strengths.get(hero1_magic, []):
        hero1_wisdom *= 1.5
        print(
        f"\n{hero1['name']}'s {hero1_magic} magic is strong against {hero2['name']}'s {hero2_magic} magic! "
        f"(Total magical power: {hero1_wisdom})"
        )
        print(
        f"{hero2['name']} uses {hero2_magic} magic and is weakened!"
        f"(Total magical power: {hero2_wisdom})"
        )

    if hero1_magic in strengths.get(hero2_magic, []):
        hero2_wisdom *= 1.5
        print(
        f"\n{hero2['name']}'s {hero2_magic} magic is strong against {hero1['name']}'s {hero1_magic} magic! "
        f"(Total magical power: {hero2_wisdom})"
        )
        print(
        f"{hero1['name']} uses {hero1_magic} magic and is weakened!"
        f"(Total magical power: {hero1_wisdom})"
        )

    if hero1_wisdom > hero2_wisdom:
        if hero1_magic == "Fire":
            print(f"In an abrupt flash of light, {hero1['name']} unleashes a powerful fire spell that engulfs {hero2['name']} in flames.\n His {hero2_magic} coudn't save him, as the fire consumed his body and melted his flesh, leaving behind nothing but his charred bones and the memory of a wizard that once was."),
        elif hero1_magic == "Ice":
            print(f"{hero1['name']} casts an ice spell that freezes {hero2['name']} in place. As his blood freezes in his veins, his body shuts off and becomes brittle, shattering into a million pieces."),
        elif hero1_magic == "Lightning":
            print(f"{hero1['name']} summons a lightning bolt that strikes {hero2['name']} with immense force. {hero2['name']} is electrocuted, his body convulsing violently as the electricity courses through him.\n His heart stops beating, and he collapses to the ground, lifeless, steam rising from the corpse of this once powerful wizard."),
        elif hero1_magic == "Earth":    
            print(f"{hero1['name']} conjures a powerful earthquake that causes the ground to shake violently beneath {hero2['name']}.\n Stones rise from the earth and strike {hero2['name']} with tremendous force, crushing him under the weight of the rocks and dirt.\n His body is battered and broken, and he is left to die in the rubble of his own defeat."),
        elif hero1_magic == "Darkness":
            print(f"{hero1['name']} summons the power of the dark forces beyond this dimension. The arena is sudenly veiled in a shroud of darkness. Demonic dark energies surround {hero2['name']} suffocating him and draining his life force, dragging him into the abyss.\nAs the shadows vanish, all that is seen is one wizard standing victorious, with no signs of {hero2['name']} left to be seen "),
        elif hero1_magic == "Light":
            print(f"{hero1['name']} emits a blinding flash of light that blinds {hero2['name']} and leaves them overwhelmed and disoriented.\nSuddenly, a beam of light comes down from the sky and strikes {hero2['name']} with divine power, incinerating him in an instant and leaving nothing but ash and a faint smell of burnt flesh in the air.\n{hero1['name']} stands there, basking in the glory of his victory, while {hero2['name']} is reduced to nothing but a memory."),
        elif hero1_magic == "Straight Hands (physical)":
            print(f"{hero2['name']} starts casting a spell when out of nowhere he is met with a punch to his face. {hero1['name']} breaks {hero2['name']}'s jaw and keeps landing furious blows, slamming him to the ground.\n {hero2['name']} is frozen in shock. He could have never anticipated this from a magic battle. But he didn't have time to react as {hero1['name']} continues to pummel him, breaking his ribs, clavicle and eventually , crushing his skull.\n {hero1['name']} rises victorious with blood dripping from his fists and shouts:\n-Everyone has a plan until they get punched in the face. Your magic is pathetic!")
        print(f"\nWinner: {hero1['name']}")
    elif hero2_wisdom > hero1_wisdom:
        if hero2_magic == "Fire":
            print(f"In an abrupt flash of light, {hero2['name']} unleashes a powerful fire spell that engulfs {hero1['name']} in flames.\n His {hero1_magic} coudn't save him, as the fire consumed his body and melted his flesh, leaving behind nothing but his charred bones and the memory of a wizard that once was."),
        elif hero2_magic == "Ice":
            print(f"{hero2['name']} casts an ice spell that freezes {hero1['name']} in place. As his blood freezes in his veins, his body shuts off and becomes brittle, shattering into a million pieces."),
        elif hero2_magic == "Lightning":
            print(f"{hero2['name']} summons a lightning bolt that strikes {hero1['name']} with immense force. {hero1['name']} is electrocuted, his body convulsing violently as the electricity courses through him.\n His heart stops beating, and he collapses to the ground, lifeless, steam rising from the corpse of this once powerful wizard."),
        elif hero2_magic == "Earth":    
            print(f"{hero2['name']} conjures a powerful earthquake that causes the ground to shake violently beneath {hero1['name']}.\n Stones rise from the earth and strike {hero1['name']} with tremendous force, crushing him under the weight of the rocks and dirt.\n His body is battered and broken, and he is left to die in the rubble of his own defeat."),
        elif hero2_magic == "Darkness":
            print(f"{hero2['name']} summons the power of the dark forces beyond this dimension. The arena is sudenly veiled in a shroud of darkness. Demonic dark energies surround {hero1['name']} suffocating him and draining his life force, dragging him into the abyss.\nAs the shadows vanish, all that is seen is one wizard standing victorious, with no signs of {hero1['name']} left to be seen "),
        elif hero2_magic == "Light":
            print(f"{hero2['name']} emits a blinding flash of light that blinds {hero1['name']} and leaves them overwhelmed and disoriented.\nSuddenly, a beam of light comes down from the sky and strikes {hero1['name']} with divine power, incinerating him in an instant and leaving nothing but ash and a faint smell of burnt flesh in the air.\n{hero2['name']} stands there, basking in the glory of his victory, while {hero1['name']} is reduced to nothing but a memory."),
        elif hero2_magic == "Straight Hands (physical)":
            print(f"{hero1['name']} starts casting a spell when out of nowhere he is met with a punch to his face. {hero2['name']} breaks {hero1['name']}'s jaw and keeps landing furious blows, slamming him to the ground.\n {hero1['name']} is frozen in shock. He could have never anticipated this from a magic battle. But he didn't have time to react as {hero2['name']} continues to pummel him, breaking his ribs, clavicle and eventually , crushing his skull.\n {hero2['name']} rises victorious with blood dripping from his fists and shouts:\n-Everyone has a plan until they get punched in the face. Your magic is pathetic!")
        print(f"\nWinner: {hero2['name']}")
    else:
        print("The two clash in a fierce battle, casting spells and countering each other's moves.\nAfter a full day of fighting, both started running out of mana and it was clear that they were clearly evenly matched.\nAfter some initial hesitation both wizards put aside their wands and approached each other and shook hands.\nThey gained a newfound respect towards each other and their magic specialty. It's a tie!")


def find_strongest_team(collection):
    print("\n--- Superior school of magic ---")

    strengths = {
        "Fire": ["Ice"],
        "Ice": ["Lightning"],
        "Lightning": ["Earth"],
        "Earth": ["Fire"],
        "Darkness": ["Fire", "Ice", "Lightning", "Earth"],
        "Light": ["Darkness"],
        "Straight Hands (physical)": []
    }

    pipeline = [
        {
            "$group": {
                "_id": {
                    "school": "$school",
                    "magic": "$magic"
                },
                "count": {"$sum": 1},
                "total_wisdom": {"$sum": "$wisdom"}
            }
        }
    ]

    results = list(collection.aggregate(pipeline))

    if not results:
        print("No schools found.")
        return

    school_data = {}

    for row in results:
        school = row["_id"]["school"]
        magic = row["_id"]["magic"]
        count = row["count"]
        total_wisdom = row["total_wisdom"]

        if school not in school_data:
            school_data[school] = {
                "total_wisdom": 0,
                "members": 0,
                "magic_counts": {}
            }

        school_data[school]["total_wisdom"] += total_wisdom
        school_data[school]["members"] += count
        school_data[school]["magic_counts"][magic] = count

    for school, data in school_data.items():
        data["average_wisdom"] = data["total_wisdom"] / data["members"]
        data["most_popular_magic"] = max(
            data["magic_counts"],
            key=data["magic_counts"].get
        )

    schools = list(school_data.keys())

    if len(schools) == 1:
        only_school = schools[0]
        print(f"Only one school exists: {only_school}")
        print(f"Average Wisdom: {school_data[only_school]['average_wisdom']:.2f}")
        print(f"Most Popular Magic: {school_data[only_school]['most_popular_magic']}")
        return

    best_school = None
    best_effective_wisdom = -1

    for school in schools:
        current_avg = school_data[school]["average_wisdom"]
        current_magic = school_data[school]["most_popular_magic"]
        boosted_avg = current_avg

        for other_school in schools:
            if school == other_school:
                continue

            other_magic = school_data[other_school]["most_popular_magic"]

            if other_magic in strengths.get(current_magic, []):
                boosted_avg = current_avg * 1.5
                break

        if boosted_avg > best_effective_wisdom:
            best_effective_wisdom = boosted_avg
            best_school = school

    print(f"Superior School of Magic: {best_school}")
    print(f"Average Wisdom: {school_data[best_school]['average_wisdom']:.2f}")
    print(f"Most Popular Magic: {school_data[best_school]['most_popular_magic']}")
    print(f"Effective Wisdom After Matchup Bonus: {best_effective_wisdom:.2f}")
    print(f"Number of Scholars: {school_data[best_school]['members']}")

def retire_hero(collection):
    print("\n--- Kick out of wizardry school---")
    name = input("Enter the name of the wizard you want to ruin the future of: ").strip()
    result = collection.delete_one({"name": name})

    if result.deleted_count > 0:
        print(f"Wizard '{name}' has been kicked out of the wizardry school.\nDespite his cries and pleas, he was stripped of his wand and was forced to live a normal life again.\nYou have never seen him so sad, but it had to be done.\nA news report comes across your desk in a couple of weeks. The headline said:\n\"Old bearded man with a funny hat found dead in his home. The cause of death was ruled out to be a suicide.\"")
    else:
        print(f"Wizard '{name}' not found. No action taken.")

def menu():
    try:
        client, db, collection = connect_db()

        # Optional quick connection test
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")

        while True:
            print("\n=== Game Menu ===")
            print("1. Enroll a wizard")
            print("2. List All Wizards")
            print("3. Battle Wizards")
            print("4. Find the Superior School of Magic")
            print("5. Ruin a wizard's future (kick them out)")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                add_superhero(collection)
            elif choice == "2":
                list_superheroes(collection)
            elif choice == "3":
                battle_superheroes(collection)
            elif choice == "4":
                find_strongest_team(collection)
            elif choice == "5":
                retire_hero(collection)
            elif choice == "6":
                print("Exiting game. Goodbye!")
                client.close()
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 6.")

    except ConnectionFailure:
        print("Could not connect to MongoDB.")
        print("Make sure MongoDB is installed and running on your machine.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    menu()