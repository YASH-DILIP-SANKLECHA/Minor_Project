"""Generate clear, locally verifiable demonstration datasets.

Only widely known public facts, deliberate public contradiction pairs, and
explicitly personal manual-review pairs are included. No fictional workshop,
gallery, collection, sample-label, or arbitrary filler statements are used.
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TARGETS = (
    ROOT / "datasets",
    ROOT / "iteration_06_frontend_final_integration" / "project" / "samples",
)

CAPITAL_FACTS = [
    ("India", "New Delhi"), ("Japan", "Tokyo"), ("France", "Paris"), ("Germany", "Berlin"),
    ("Italy", "Rome"), ("Spain", "Madrid"), ("United Kingdom", "London"),
    ("United States", "Washington, D.C."), ("Canada", "Ottawa"), ("Australia", "Canberra"),
    ("China", "Beijing"), ("Brazil", "Brasilia"), ("Mexico", "Mexico City"),
    ("Argentina", "Buenos Aires"), ("Egypt", "Cairo"), ("Kenya", "Nairobi"),
    ("Nigeria", "Abuja"), ("United Arab Emirates", "Abu Dhabi"),
    ("Saudi Arabia", "Riyadh"), ("Russia", "Moscow"), ("South Korea", "Seoul"),
    ("Thailand", "Bangkok"), ("Netherlands", "Amsterdam"), ("Belgium", "Brussels"),
    ("Sweden", "Stockholm"), ("Norway", "Oslo"), ("Finland", "Helsinki"),
    ("Denmark", "Copenhagen"), ("Poland", "Warsaw"), ("Greece", "Athens"),
    ("Portugal", "Lisbon"), ("Austria", "Vienna"), ("Switzerland", "Bern"),
    ("Ireland", "Dublin"), ("Hungary", "Budapest"), ("Romania", "Bucharest"),
    ("Bulgaria", "Sofia"), ("Pakistan", "Islamabad"), ("Bangladesh", "Dhaka"),
    ("Nepal", "Kathmandu"), ("Bhutan", "Thimphu"), ("Vietnam", "Hanoi"),
    ("Philippines", "Manila"), ("Malaysia", "Kuala Lumpur"), ("New Zealand", "Wellington"),
    ("Peru", "Lima"), ("Chile", "Santiago"), ("Colombia", "Bogota"),
    ("Ecuador", "Quito"), ("Panama", "Panama City"), ("Costa Rica", "San Jose"),
    ("Cuba", "Havana"), ("Jamaica", "Kingston"), ("Morocco", "Rabat"),
    ("Ghana", "Accra"), ("Ethiopia", "Addis Ababa"), ("Tanzania", "Dodoma"),
    ("Uganda", "Kampala"), ("Rwanda", "Kigali"), ("Senegal", "Dakar"),
    ("Algeria", "Algiers"), ("Tunisia", "Tunis"),
]

CURRENCY_FACTS = [
    ("India", "Indian rupee"), ("Japan", "Japanese yen"), ("United States", "US dollar"),
    ("United Kingdom", "pound sterling"), ("China", "Chinese yuan"),
    ("South Korea", "South Korean won"), ("Thailand", "Thai baht"),
    ("Russia", "Russian ruble"), ("Brazil", "Brazilian real"),
    ("Mexico", "Mexican peso"), ("Canada", "Canadian dollar"),
    ("Australia", "Australian dollar"), ("New Zealand", "New Zealand dollar"),
    ("Switzerland", "Swiss franc"), ("Sweden", "Swedish krona"),
    ("Norway", "Norwegian krone"), ("Denmark", "Danish krone"),
    ("Poland", "Polish zloty"), ("Turkey", "Turkish lira"),
    ("Saudi Arabia", "Saudi riyal"), ("United Arab Emirates", "UAE dirham"),
    ("Egypt", "Egyptian pound"), ("Nigeria", "Nigerian naira"),
    ("Kenya", "Kenyan shilling"), ("South Africa", "South African rand"),
    ("Morocco", "Moroccan dirham"), ("Pakistan", "Pakistani rupee"),
    ("Bangladesh", "Bangladeshi taka"), ("Nepal", "Nepalese rupee"),
    ("Indonesia", "Indonesian rupiah"), ("Malaysia", "Malaysian ringgit"),
    ("Singapore", "Singapore dollar"), ("Philippines", "Philippine peso"),
    ("Vietnam", "Vietnamese dong"),
]

KNOWN_FACTS = [
    ("The Ganges", "a river in India"), ("The Nile", "a major river in Africa"),
    ("The Eiffel Tower", "located in Paris, France"), ("The Taj Mahal", "located in Agra, India"),
    ("The Great Wall of China", "located in China"), ("The Sahara", "a desert in Africa"),
    ("The Amazon rainforest", "primarily in South America"), ("Mount Everest", "in the Himalayas"),
    ("The Pacific Ocean", "the largest ocean on Earth"), ("The Pyramids of Giza", "located in Egypt"),
    ("The Statue of Liberty", "located in New York City"), ("The Colosseum", "located in Rome, Italy"),
    ("The Sydney Opera House", "located in Sydney, Australia"), ("Machu Picchu", "located in Peru"),
    ("The Grand Canyon", "located in Arizona, United States"),
    ("Water", "freezes at 0 degrees Celsius at standard atmospheric pressure"),
    ("Water", "boils at 100 degrees Celsius at standard atmospheric pressure"),
    ("The Earth", "the third planet from the Sun"), ("The Sun", "a star"),
    ("The Moon", "Earth's natural satellite"), ("Mars", "often called the Red Planet"),
    ("Jupiter", "the largest planet in the Solar System"), ("The human heart", "four chambers"),
    ("Gold", "the chemical symbol Au"), ("Oxygen", "the chemical symbol O"),
    ("The chemical formula of water", "H2O"), ("A triangle", "three sides"),
    ("A week", "seven days"), ("The atomic number of carbon", "6"),
    ("The atomic number of oxygen", "8"), ("The atomic number of caesium", "55"),
    ("Light", "faster than sound"), ("Plants", "use photosynthesis to make food"),
]

PUBLIC_CONFLICTS = [
    ("The capital of India is New Delhi.", "The capital of India is Mumbai."),
    ("The capital of Japan is Tokyo.", "The capital of Japan is Osaka."),
    ("The Ganges is a river in India.", "The Ganges is a mountain in India."),
    ("The Eiffel Tower is located in Paris, France.", "The Eiffel Tower is located in Mumbai, India."),
    ("Water freezes at 0 degrees Celsius at standard atmospheric pressure.", "Water freezes at 100 degrees Celsius at standard atmospheric pressure."),
    ("The Earth is the third planet from the Sun.", "The Earth is the fifth planet from the Sun."),
    ("The Sun is a star.", "The Sun is a planet."),
    ("The Taj Mahal is located in Agra, India.", "The Taj Mahal is located in London, England."),
    ("The chemical formula of water is H2O.", "The chemical formula of water is CO2."),
    ("A week contains seven days.", "A week contains twelve days."),
    ("Gold has the chemical symbol Au.", "Gold has the chemical symbol Ag."),
    ("The Sahara is a desert in Africa.", "The Sahara is a rainforest in Antarctica."),
    ("The Nile is a major river in Africa.", "The Nile is a major river in Antarctica."),
    ("The Great Wall of China is located in China.", "The Great Wall of China is located in Brazil."),
    ("Mount Everest is the highest mountain above sea level.", "Mount Everest is the deepest ocean trench."),
    ("The Pacific Ocean is the largest ocean on Earth.", "The Pacific Ocean is the smallest ocean on Earth."),
    ("The capital of France is Paris.", "The capital of France is Lyon."),
    ("The currency of India is the Indian rupee.", "The currency of India is the Indian dollar."),
    ("The currency of Japan is the Japanese yen.", "The currency of Japan is the Japanese dollar."),
    ("The national animal of India is the Bengal tiger.", "The national animal of India is the lion."),
]

MANUAL_CONFLICTS = [
    ("My dog is named Bruno.", "My dog is named Brownie."),
    ("Our project meeting starts at 9 AM.", "Our project meeting starts at 3 PM."),
    ("My bicycle is stored in garage A.", "My bicycle is stored in garage B."),
    ("My emergency contact is Rohan.", "My emergency contact is Arun."),
    ("Our home Wi-Fi password is Cedar-91.", "Our home Wi-Fi password is Maple-62."),
    ("My locker code is 4102.", "My locker code is 5629."),
    ("My classroom seat is 12.", "My classroom seat is 24."),
    ("Our presentation room is B201.", "Our presentation room is C105."),
    ("My project supervisor is Professor Mehta.", "My project supervisor is Professor Rao."),
    ("Our team meeting day is Monday.", "Our team meeting day is Friday."),
    ("My laptop is stored in cabinet 4.", "My laptop is stored in cabinet 7."),
    ("Our lab access code is 1357.", "Our lab access code is 2468."),
    ("My preferred contact number ends in 4412.", "My preferred contact number ends in 8831."),
    ("Our project folder password is Blue-47.", "Our project folder password is Green-82."),
    ("My assigned mentor is Ananya.", "My assigned mentor is Vikram."),
]


def public_fact_lines() -> list[str]:
    lines: list[str] = []
    for country, capital in CAPITAL_FACTS:
        lines.extend((f"The capital of {country} is {capital}.", f"{capital} is the capital of {country}."))
    for country, currency in CURRENCY_FACTS:
        lines.extend((f"The currency of {country} is the {currency}.", f"{country} uses the {currency} as its currency."))
    lines.extend(f"{subject} is {predicate}." for subject, predicate in KNOWN_FACTS)
    return lines


def canonical_public_facts() -> list[str]:
    """Return one non-paraphrased, globally known statement per fact."""
    lines = [f"The capital of {country} is {capital}." for country, capital in CAPITAL_FACTS]
    lines.extend(
        f"The currency of {country} is the {currency}."
        for country, currency in CURRENCY_FACTS
    )
    lines.extend(f"{subject} is {predicate}." for subject, predicate in KNOWN_FACTS)
    return lines


def _arithmetic_facts() -> list[str]:
    """Create distinct universally verifiable statements for large samples.

    Arithmetic statements are factual, non-personal, and do not depend on a
    fictional organization, collection, or unknown real-world detail. They
    provide scale while geography, currency, landmark, and science facts stay
    present throughout every sample.
    """
    facts: list[str] = []
    for first in range(11, 200):
        for second in range(7, 48):
            facts.append(f"The sum of {first} and {second} is {first + second}.")
    return facts


def globally_known_facts(required_count: int, excluded: set[str]) -> list[str]:
    """Return distinct public facts, excluding controlled contradiction truths."""
    facts = [
        fact for fact in canonical_public_facts()
        if fact not in excluded
    ]
    facts.extend(_arithmetic_facts())
    unique_facts = list(dict.fromkeys(facts))
    if len(unique_facts) < required_count:
        raise AssertionError("Not enough globally verifiable facts for the requested sample.")
    return unique_facts[:required_count]


def build_dataset(
    total: int,
    public_count: int,
    manual_count: int,
    final_after_manual: int,
) -> list[str]:
    """Build a realistic sample with a declared, non-extreme final size.

    Independent facts appear once. Exact duplicate examples are added later
    in the file, never immediately beside the original statement. Public and
    personal conflict sides are also separated, which makes the sample read
    like a normal mixed dataset rather than a sequence of artificial pairs.
    """
    if public_count > len(PUBLIC_CONFLICTS) or manual_count > len(MANUAL_CONFLICTS):
        raise ValueError("Requested more controlled conflict pairs than available.")

    base_count = final_after_manual - public_count - manual_count
    duplicate_count = total - base_count - (2 * public_count) - (2 * manual_count)
    if base_count < 1 or duplicate_count < 0:
        raise ValueError("The requested dataset size and final size are inconsistent.")

    public_true = [first for first, _ in PUBLIC_CONFLICTS[:public_count]]
    public_false = [second for _, second in PUBLIC_CONFLICTS[:public_count]]
    manual_first = [first for first, _ in MANUAL_CONFLICTS[:manual_count]]
    manual_second = [second for _, second in MANUAL_CONFLICTS[:manual_count]]
    independent_facts = globally_known_facts(
        base_count,
        set(public_true) | set(manual_first),
    )
    exact_repeats = [
        independent_facts[index % len(independent_facts)]
        for index in range(duplicate_count)
    ]
    lines = [
        *independent_facts,
        *public_true,
        *manual_first,
        *exact_repeats,
        *public_false,
        *manual_second,
    ]
    if len(lines) != total:
        raise AssertionError(f"Sample has {len(lines)} lines, not {total}.")
    return lines


def write_samples() -> None:
    specs = (
        ("01_india_120_lines.txt", 120, 10, 5, 75),
        ("02_world_geography_1000_lines.txt", 1000, 20, 6, 700),
        ("03_civics_history_5000_lines.txt", 5000, 20, 10, 3000),
        ("04_science_society_10000_lines.txt", 10000, 20, 15, 6500),
    )
    expected = [
        "CLEAN SAMPLE DATASETS", "", "All non-personal statements are widely known public facts.",
        "The only false public statements are deliberate contradiction-test pairs.",
        "The only personal statements are deliberate manual-verification pairs.",
        "No fictional workshop, gallery, collection, sample-label, or arbitrary filler statements are included.", "",
    ]
    for name, total, public_count, manual_count, final_after_manual in specs:
        lines = build_dataset(total, public_count, manual_count, final_after_manual)
        if len(lines) != total:
            raise AssertionError(f"{name} contains {len(lines)} lines, not {total}.")
        for target in TARGETS:
            target.mkdir(parents=True, exist_ok=True)
            (target / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        expected.extend((
            name,
            f"- Total lines: {total}",
            f"- Deliberate public Ollama contradiction pairs: {public_count}",
            f"- Deliberate personal manual-verification pairs: {manual_count}",
            f"- Intended duplicate removals: {total - final_after_manual - public_count - manual_count}",
            f"- Intended lines after duplicate and Ollama decisions: {final_after_manual + manual_count}",
            f"- Intended final lines after all manual selections: {final_after_manual}",
            "- Repeated statements are distributed away from their originals; no adjacent reversed sentence pairs are used.",
            "- Remaining statements are distinct globally verifiable geography, currency, science, or arithmetic facts.",
        ))
        expected.append("")
    for target in TARGETS:
        (target / "EXPECTED_RESULTS.txt").write_text("\n".join(expected) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_samples()
