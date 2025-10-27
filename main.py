from typing import List

class UserInputValidator:
    def __init__(self):
        self.positive_integers = []
        self.invalid_inputs = []

    def validate_positive_integers(self, input:List[str]) -> None:
        for i in input:
            if i.isdigit() and int(i) > 0:
                self.positive_integers.append(int(i))
            else:
                self.invalid_inputs.append(i)

    def validation_summary(self) -> str:
        print(f"Valid positive integers: {self.positive_integers}\nInvalid inputs: {self.invalid_inputs}")


