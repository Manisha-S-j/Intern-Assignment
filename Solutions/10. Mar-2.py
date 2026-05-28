# Assignment Name : ML Idea Generator
# Description : Suggest ML problems in college, healthcare, shopping and describe input → output.
# ML Idea Generator
import random
# Define categories and corresponding ML problem ideas
categories = {
    'College': [
        'Predict student performance based on study habits and attendance.',
        'Classify students into different learning styles using survey data.',
        'Recommend courses to students based on their interests and past performance.'
    ],
    'Healthcare': [
        'Predict patient readmission rates based on medical history and treatment plans.',
        'Classify medical images to assist in diagnosis of diseases.',
        'Recommend personalized treatment plans based on patient data and outcomes.'
    ],
    'Shopping': [
        'Predict customer churn based on purchase history and engagement.',
        'Classify products into categories based on descriptions and images.',
        'Recommend products to customers based on their browsing and purchase history.'
    ]
}
# Function to generate a random ML problem idea
def generate_ml_idea():
    category = random.choice(list(categories.keys()))
    idea = random.choice(categories[category])
    return category, idea
# Generate and display a random ML problem idea
category, idea = generate_ml_idea()
print(f"Category: {category}")
print(f"ML Problem Idea: {idea}")
# Describe input and output for the generated ML problem idea
if category == 'College':
    if 'Predict student performance' in idea:
        print("Input: Data on study habits, attendance, and past performance.")
        print("Output: Predicted performance level (e.g., high, medium, low).")
    elif 'Classify students' in idea:
        print("Input: Survey data on learning preferences and behaviors.")
        print("Output: Classified learning style (e.g., visual, auditory, kinesthetic).")
    elif 'Recommend courses' in idea:
        print("Input: Student interests, past course performance, and academic goals.")
        print("Output: Recommended courses for the next semester.")
elif category == 'Healthcare':
    if 'Predict patient readmission rates' in idea:
        print("Input: Patient medical history, treatment plans, and demographic data.")
        print("Output: Predicted readmission risk (e.g., high, medium, low).")
    elif 'Classify medical images' in idea:
        print("Input: Medical images (e.g., X-rays, MRIs) and associated metadata.")
        print("Output: Classified diagnosis (e.g., healthy, disease A, disease B).")
    elif 'Recommend personalized treatment plans' in idea:
        print("Input: Patient data including medical history, current condition, and treatment outcomes.")
        print("Output: Recommended treatment plan tailored to the patient.")
elif category == 'Shopping':
    if 'Predict customer churn' in idea:
        print("Input: Customer purchase history, engagement metrics, and demographic data.")
        print("Output: Predicted churn risk (e.g., high, medium, low).")
    elif 'Classify products' in idea:
        print("Input: Product descriptions, images, and metadata.")
        print("Output: Classified product category (e.g., electronics, clothing, home goods).")
    elif 'Recommend products' in idea:
        print("Input: Customer browsing history, purchase history, and preferences.")
        print("Output: Recommended products for the customer to consider.")
        