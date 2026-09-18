all_text = """
PHOTOSYNTHESIS

Photosynthesis is the process by which green plants prepare their own food using sunlight.
It mainly takes place in the leaves of plants.
Inside the leaves are tiny structures called chloroplasts.
Chloroplasts contain chlorophyll, the green pigment that absorbs sunlight.
Plants take in carbon dioxide from the atmosphere through stomata.
They absorb water from the soil through their roots.
Using sunlight energy, plants combine carbon dioxide and water.
This process produces glucose, which acts as food for the plant.
Oxygen is released into the atmosphere as a byproduct.
Photosynthesis is important because it provides food and oxygen for living organisms.

Equation:
6CO2 + 6H2O --(sunlight, chlorophyll)--> C6H12O6 + 6O2


PLANT RESPIRATION

Plant respiration is the process by which plants release energy from food.
It occurs in all living cells of the plant throughout the day and night.
During respiration, plants use oxygen to break down glucose molecules.
This process releases energy needed for growth and other life activities.
Carbon dioxide and water are produced as waste products.
Respiration mainly occurs inside structures called mitochondria.
Unlike photosynthesis, respiration does not require sunlight.
The energy released helps plants absorb nutrients and repair tissues.
Plant respiration is essential for the survival and proper functioning of plants.

Equation:
C6H12O6 + 6O2 --> 6CO2 + 6H2O + Energy
"""

from ollama import chat

response = chat(
    model="llama3",
    messages=[
        {"role": "user", "content": "How do I check if a Python object is an instance of a class?"}
    ]
)

print(response["message"]["content"])