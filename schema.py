study_guide_schema = {
    "type": "OBJECT",
    "properties": {
        "summary": {
            "type": "STRING"
        },

        "keyConcepts": {
            "type": "ARRAY",
            "items": {
                "type": "STRING"
            }
        },

        "flashcards": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "question": {
                        "type": "STRING"
                    },
                    "answer": {
                        "type": "STRING"
                    }
                }
            }
        },

        "mcqs": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {

                    "question": {
                        "type": "STRING"
                    },

                    "options": {
                        "type": "ARRAY",
                        "items": {
                            "type": "STRING"
                        }
                    },

                    "answer": {
                        "type": "STRING"
                    }

                }
            }
        },

        "vivaQuestions": {
            "type": "ARRAY",
            "items": {
                "type": "STRING"
            }
        },

        "mindMap": {
            "type": "STRING"
        },

        "revision": {
            "type": "ARRAY",
            "items": {
                "type": "STRING"
            }
        },

        "importantTopics": {
            "type": "ARRAY",
            "items": {
                "type": "STRING"
            }
        }

    }
}