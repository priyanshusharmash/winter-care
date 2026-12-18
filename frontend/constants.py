from components.User import User,UserType
from components.Question import Question

APPLICATION_NAME="Winter Care"
USERS=[User(name='Aanya',type=UserType.Guardian),User(name='Ankit',type=UserType.CareRecipient)]
SAMPLE_QUESTIONS= [
    Question(
        1,
        "How are you feeling today?",
        ["Very Good", "Good", "Okay", "Unwell", "Very Unwell"]
    ),
    Question(
        2,
        "Are you experiencing any cold or flu symptoms?",
        ["None", "Runny Nose", "Cough", "Sore Throat", "Fever"]
    ),
    Question(
        3,
        "How comfortable is your body temperature?",
        ["Very Cold", "Cold", "Comfortable", "Too Warm"]
    ),
    Question(
        4,
        "How well did you sleep last night?",
        ["Very Well", "Well", "Average", "Poorly", "Very Poorly"]
    ),
    Question(
        5,
        "Are you experiencing any body pain?",
        ["None", "Mild", "Moderate", "Severe"]
    ),
    Question(
        6,
        "How would you rate your energy level today?",
        ["Very High", "High", "Moderate", "Low", "Very Low"]
    ),
    Question(
        7,
        "Have you consumed enough water today?",
        ["Yes", "Somewhat", "No"]
    ),
    Question(
        8,
        "Have you eaten your meals properly today?",
        ["Yes", "Partially", "No"]
    ),
    Question(
        9,
        "Are you experiencing any breathing difficulties?",
        ["None", "Mild", "Moderate", "Severe"]
    ),
    Question(
        10,
        "Have you taken your prescribed medications today?",
        ["Yes", "Partially", "No", "Not Applicable"]
    ),
    Question(
        11,
        "Have you experienced dizziness or weakness today?",
        ["None", "Mild", "Moderate", "Severe"]
    ),
    Question(
        12,
        "How would you describe your mood today?",
        ["Very Happy", "Happy", "Neutral", "Sad", "Very Sad"]
    ),
    Question(
        13,
        "Have you been able to stay warm and comfortable today?",
        ["Yes", "Mostly", "Sometimes", "No"]
    ),
    Question(
        14,
        "Have you experienced unusual tiredness or fatigue?",
        ["None", "Mild", "Moderate", "Severe"]
    ),
    Question(
        15,
        "Do you need any assistance from your guardian today?",
        [
            "No Assistance",
            "Medication",
            "Food or Water",
            "Warm Clothing",
            "Medical Assistance",
            "Other"
        ]
    )
]