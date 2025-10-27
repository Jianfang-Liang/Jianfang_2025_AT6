from main import UserInputValidator

# Instance 1
validator1 = UserInputValidator()
validator1.validate_positive_integers(["-1", "abc", "3", "4"])
validator1.validation_summary()

# Instance 2
validator2 = UserInputValidator()
validator2.validate_positive_integers(["-100", "0", "apple", "40.6","100"])
validator2.validation_summary()