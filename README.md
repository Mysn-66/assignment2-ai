# CS3081 – Assignment 2: Search and Knowledge

## Student Information
- Name: Maysoon Idris
- Student ID: S23108474

## Project Description
This assignment includes two parts related to Artificial Intelligence concepts.

Part 1 uses Breadth-First Search (BFS) to find a path between cities in a city map.  
Part 2 uses a Knowledge Base and logical reasoning to answer questions about a mystery case.

## Part 1: Search
In `assign2_part1_search.py`, I implemented BFS to search from Makkah to Yanbu.  
The program uses a queue to visit cities level by level until it finds the goal city.

The city map includes cities such as Makkah, Jeddah, Taif, Riyadh, Madinah, Dammam, Abha, and Yanbu.

## Part 2: Knowledge
In `assign2_part2_knowledge.py`, I completed the missing TODO parts by:
- Defining the missing symbol for Nora being suspicious
- Adding Nora’s alibi to the knowledge base
- Adding an implication rule about suspicion

The program uses propositional logic and model checking from `logic.py` to answer queries such as:
- Is Lina guilty?
- Is Nora suspicious?
- Does Sara have a key?

## Challenges
One challenge was understanding how BFS explores cities step by step.  
Another challenge was writing logical rules correctly using symbols, negation, and implication.

## How to Run

Run Part 1:

```bash
python3 assign2_part1_search.py