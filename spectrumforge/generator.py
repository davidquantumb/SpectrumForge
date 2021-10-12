"""Functionality for creating human-like project pitches."""

import random
from typing import Dict, List, Optional

FLAVORS: Dict[str, List[Dict[str, str]]] = {
    "web2": [
        {"tag": "infrastructure", "tone": "serviceable tooling that relieves busy work"},
        {"tag": "bot", "tone": "light automation that runs on nightly cron"},
    ],
    "web3": [
        {"tag": "wallet", "tone": "decentralized helper for cross-chain chores"},
        {"tag": "studio", "tone": "playground for cultural artifacts and smart contracts"},
    ],
}

MEDIUMS = [
    "dashboard",
    "command palette",
    "micro-service",
    "sketchbook",
    "voice assistant",
    "notebook",
]

PROBLEMS = [
    "too many one-off scripts scattered across projects",
    "daily context switching without a simple habit tracker",
    "manual execution of repetitive research steps",
    "no lightweight way to combine data and story in a single draft",
]

FUNCTIONS = [
    "pulse",
    "forge",
    "compass",
    "lighthouse",
    "studio",
    "atlas",
]

STACKS: Dict[str, List[str]] = {
    "web2": [
        "Flask + SQLite + Alpine.js",
        "FastAPI + Postgres + HTMX",
        "Django + Channels + Tailwind",
    ],
    "web3": [
        "Thirdweb + Core contracts + React",
        "Foundry + ethers.js + Svelte",
        "Hardhat + IPFS + Vue",
    ],
}

ROADMAP_BULLETS = [
    "Outline the persona and why the feature helps them at night.",
    "Sketch minimal UI/voice interface with wireframes and commands.",
    "Prototype a single data flow and document how to iterate.",
]

HOOKS = [
    "Ship a simple CLI first so I can get feedback without UI politics.",
    "Keep the first release just enough to build momentum on the side.",
    "Treat the project like a lab notebook, logging experiments automatically.",
]


def _random_choice(pool: List[str], rand: random.Random) -> str:
    return rand.choice(pool)


def generate_project(seed: Optional[int] = None) -> Dict[str, object]:
    """Produce a new, believable solo-project idea."""
    rand = random.Random(seed)
    flavor_type = rand.choice(list(FLAVORS))
    flavor = rand.choice(FLAVORS[flavor_type])
    medium = _random_choice(MEDIUMS, rand)
    function = _random_choice(FUNCTIONS, rand)
    stack = _random_choice(STACKS[flavor_type], rand)
    problem = _random_choice(PROBLEMS, rand)
    hook = _random_choice(HOOKS, rand)

    title = f"{function.title()} {medium.title()} for {flavor['tag']}"
    description = (
        f"A {flavor_type} {medium} that solves {problem} while feeling "
        f"{flavor['tone']}."
    )

    roadmap = [
        f"{ROADMAP_BULLETS[0]} ({stack.split()[0]})",
        ROADMAP_BULLETS[1],
        ROADMAP_BULLETS[2],
    ]

    return {
        "title": title,
        "flavor": flavor_type,
        "problem": problem,
        "description": description,
        "stack": stack,
        "hook": hook,
        "roadmap": roadmap,
    }
