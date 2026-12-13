


class HabbitTracker:
    """Class for Habbit"""
    def __init__(self, habbit: str, completed: bool):
        self._habbit: str = habbit
        self._completed: bool = completed
        self._create_habbit = []

    def create_habbit(self):
        """Create a Habbit"""
        self._completed = False
        self._create_habbit.append({self._habbit: self._completed})
        return self._create_habbit

    def delete_habbit(self):
        """Delete a Habbit"""
        pass

    def update_habbit_complete(self):
        """Mark a habbit as complete"""
        pass

    def update_habbit_incomplete(self):
        """Mark a habbit as incomplete"""
        pass


ht = HabbitTracker("Hello", True)
ht1 = HabbitTracker("Hi", True)

print(ht.create_habbit())
print(ht1.create_habbit())

