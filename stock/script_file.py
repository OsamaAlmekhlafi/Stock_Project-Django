def count_words_in_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            # Split the content into words based on whitespace
            words = content.split()
            # Count the number of words
            word_count = len(words)
            return word_count
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # Replace 'your_file.txt' with the path to your text file
    file_path = 'your_file.txt'
    word_count = count_words_in_file(file_path)
    
    if word_count is not None:
        print(f"The number of words in the file is: {word_count}")




class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self, percentage):
        # Increase the salary by a given percentage
        raise_amount = self.salary * (percentage / 100)
        self.salary += raise_amount
        return self.salary

    def __str__(self):
        return f"Employee Name: {self.name}, Salary: {self.salary:.2f}"


class Manager(Employee):
    def apply_raise(self, percentage):
        #increase the salary by a given percentage plus an additional 5%.

        super().apply_raise(percentage)  # Apply the regular raise
        # Apply an additional 5% raise
        additional_raise = self.salary * 0.05
        self.salary += additional_raise
        return self.salary

    def __str__(self):
        return f"Manager Name: {self.name}, Salary: {self.salary:.2f}"


# Example usage
if __name__ == "__main__":
    emp = Employee("Osama", 60000)
    print(emp)  # Before raise
    emp.apply_raise(10)  # Apply a 10% raise
    print(emp)  # After raise

    mgr = Manager("Ghamdan", 10000)
    print(mgr)  # Before raise
    mgr.apply_raise(10)  # Apply a 10% raise
    print(mgr)  # After raise



def group_people_by_age(people):
    age_groups = {
        "under_20": [],
        "20-30": [],
        "31-40": [],
        # "41-50": [],
        # "51-60": [],
        "61_and_above": []
    }

    for person in people:
        age = person.get("age")
        name = person.get("name")

        if age < 20:
            age_groups["under_20"].append(name)
        elif 20 <= age <= 30:
            age_groups["20-30"].append(name)
        # elif 31 <= age <= 40:
        #     age_groups["31-40"].append(name)
        # elif 41 <= age <= 50:
        #     age_groups["41-50"].append(name)
        # elif 51 <= age <= 60:
        #     age_groups["51-60"].append(name)
        else:
            age_groups["61_and_above"].append(name)

    return age_groups

# Example usage
if __name__ == "__main__":
    people = [
        {"name": "Ali", "age": 22},
        {"name": "Reem", "age": 19},
        {"name": "Kamel", "age": 29},
  
    ]

    grouped_people = group_people_by_age(people)
    print(grouped_people)
    # print(people)