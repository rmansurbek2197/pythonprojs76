class JokeGenerator:
    def __init__(self):
        self.jokes = [
            "Why don't scientists trust atoms? Because they make up everything.",
            "Why was the math book sad? Because it had too many problems.",
            "Why did the scarecrow win an award? Because he was outstanding in his field.",
            "What do you call a fake noodle? An impasta.",
            "Why did the bicycle fall over? Because it was two-tired.",
            "Why did the chicken cross the playground? To get to the other slide.",
            "What do you call a group of cows playing instruments? A moo-sical band.",
            "Why did the banana go to the doctor? He wasn't peeling well.",
            "Why did the astronaut break up with his girlfriend? Because he needed space.",
            "What do you call a bear with no socks on? Barefoot.",
            "Why did the computer go to the doctor? It had a virus.",
            "Why did the kid bring a ladder to school? He wanted to reach his full potential.",
            "Why did the orange stop in the middle of the road? Because it ran out of juice.",
            "Why did the rabbit go to the doctor? Because he had hare loss.",
            "What do you call a can opener that doesn't work? A can't opener.",
            "Why did the baker go to the bank? He needed dough.",
            "Why did the mushroom go to the party? Because he was a fun-gi.",
            "Why did the pencil break up with the eraser? It was a sharp move.",
            "Why did the dog go to the vet? Because he was feeling ruff.",
            "What do you call a dog that does magic tricks? A labracadabrador.",
            "Why did the cat join a band? Because he wanted to be a purr-cussionist.",
            "Why did the elephant quit the circus? Because he was tired of working for peanuts.",
            "Why did the kid put his homework in the freezer? Because it was a cool assignment.",
            "Why did the turkey join the band? He was a drumstick.",
            "Why did the grape stop in the middle of the road? Because it ran out of juice."
        ]

    def get_joke(self):
        import random
        return random.choice(self.jokes)

    def add_joke(self, joke):
        self.jokes.append(joke)

    def remove_joke(self, joke):
        if joke in self.jokes:
            self.jokes.remove(joke)

    def get_all_jokes(self):
        return self.jokes

def main():
    generator = JokeGenerator()
    while True:
        print("1. Get a random joke")
        print("2. Add a joke")
        print("3. Remove a joke")
        print("4. Get all jokes")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            print(generator.get_joke())
        elif choice == "2":
            joke = input("Enter a joke: ")
            generator.add_joke(joke)
        elif choice == "3":
            joke = input("Enter a joke to remove: ")
            generator.remove_joke(joke)
        elif choice == "4":
            print(generator.get_all_jokes())
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()