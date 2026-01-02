class Robot:

    species = "Machine"

    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    def introduce(self):
        print("Hello! I am", self.name)
        print("My model is", self.model)
        print("My purpose is to", self.purpose)

    def work(self):
        print(self.name, "is now working 🤖")

my_robot = Robot("RoboX", "RX-101", "help humans with daily tasks")

my_robot.introduce()
my_robot.work()
