class HabbitTracker:
    """Class for Habbit"""
    def __init__(self):
        self._habbits = {}

    def create_habbit(self, habbit, completed=False):
        """Create a Habbit"""
        self._habbits[habbit] = completed

    def show_all_habbits(self):
        """Shows all habbits in list"""
        for habbit, completed in self._habbits.items():
            print(f"{habbit} : {completed}")
            

    def delete_habbit(self, habbit):
        """Delete a Habbit"""
        for habbit in self._habbits:
            del self._habbits[habbit]
            break

    def update_habbit_complete(self, habbit):
        """Mark a habbit as complete"""
        if habbit in self._habbits:
            self._habbits[habbit] = True
        else:
            print("No habbit matching that name")

    def update_habbit_incomplete(self, habbit):
        """Mark a habbit as incomplete"""
        if habbit in self._habbits:
            self._habbits[habbit] = False
        else: 
            print("No habbit matching that name")

def CLI():
    """Entrypoint for CLI"""
    ht = HabbitTracker()
    while True:
        print("Welcome to the habbit tracker\nEnter a number for the following options\n1: Create a Habbit\n2: Show all habbits\n3: Mark habit as complete\n4: Delete a habbit\n5: Quit")
        user_input = str(input(""))
        match user_input:
            case "1":
                habbit = input("Name of habbit: ")
                ht.create_habbit(habbit=habbit)
            case "2":
                ht.show_all_habbits()
            case "3":
                habbit = input("Enter habit to mark as complete: ")
                ht.update_habbit_complete(habbit=habbit)
            case "4":
                habbit = input ("Enter name of habbit you want to delete")
                ht.delete_habbit(habbit=habbit)
            case "5":
                print("You have quite goodbye")
                break
            case _:
                print("Enter 1 or 2")
    
CLI()