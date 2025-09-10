from commands2 import Command
from intake_subsystem import Intake
from wpilib import XboxController


class IntakeCloseCommand(Command):
    def __init__(self, intake: Intake) -> None:
        super().__init__()

        self.intake = intake

        # Tell the scheduler this requires the drivetrain
        self.addRequirements(self.intake)

    def initialize(self):
        pass

    def execute(self):
        self.intake.close_intake()

    def isFinished(self) -> bool:     # Since this is the default task for the drivetrain, don't end it
        return True

    def end(self, interrupted: bool):   # Stop the robot (but we should never get here)
             pass
