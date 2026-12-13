


class HabbitTracker:
    """Class for Habbit"""
    def __init__(self):
        self._habbits = []

    def create_habbit(self, habbit, completed=False):
        """Create a Habbit"""
        self._habbits.append({habbit: completed})

    def show_all_habbits(self):
        """Shows all habbits in list"""
        for habbit in self._habbits:
            print(habbit)
            

    def delete_habbit(self):
        """Delete a Habbit"""
        pass

    def update_habbit_complete(self):
        """Mark a habbit as complete"""
        pass

    def update_habbit_incomplete(self):
        """Mark a habbit as incomplete"""
        pass


def CLI():
    ht = HabbitTracker()
    while True:
        print("Welcome to the habbit tracker\nEnter a number for the following options\n1: Create a Habbit\n2: Show all habbits\n3: Quit")
        user_input = str(input(""))
        match user_input:
            case "1":
                habbit = input("Name of habbit: ")
                ht.create_habbit(habbit)

            case "2":
                ht.show_all_habbits()
            case "3":
                print("You have quit, goodbye")
                break
            case _:
                print("Enter 1 or 2")
    

        



CLI()