from commands2 import Command
from intake_subsystem import Intake
from wpilib import XboxController


class IntakeCommand(Command):
    def __init__(self, intake: Intake, controller : XboxController ) -> None:
        super().__init__()

        self.intake = intake
        self.controller = controller

        # Tell the scheduler this requires the drivetrain
        self.addRequirements(self.intake)

    def initialize(self):
        pass

    def execute(self):
        self.intake.spinintake(self.controller.getRightY())

    def isFinished(self) -> bool:     # Since this is the default task for the drivetrain, don't end it
        return False

    def end(self, interrupted: bool):   # Stop the robot (but we should never get here)
               self.intake.spinintake(self.controller.getRightY())
