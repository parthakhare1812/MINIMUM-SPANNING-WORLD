from uuid import uuid4


class Packet:

    def __init__(self, source, destination):

        self.id = str(uuid4())

        self.source = source
        self.destination = destination

        self.current_node = source

        self.completed = False

        self.path = []

    def move_to(self, node):

        self.current_node = node

        self.path.append(node)

        if node == self.destination:
            self.completed = True

    def serialize(self):

        return {
            "id": self.id,
            "source": self.source,
            "destination": self.destination,
            "current_node": self.current_node,
            "completed": self.completed
        }