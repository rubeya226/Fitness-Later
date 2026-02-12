from datetime import datetime

class Tracking:
  def __init__(self):
    #weekly stats
    self.workouts_complete_week = 0
    self.sets_completed_week = 0
    self.sets_upper_body_week = 0
    self.sets_lower_body_week = 0
    self.sets_core_week = 0
    self.sets_arms_week = 0
    self.sets_cardio_week = 0

    #all time stats
    self.workouts_complete_comp = 0
    self.sets_completed_comp = 0
    self.sets_upper_body_comp = 0
    self.sets_lower_body_comp = 0
    self.sets_core_comp = 0
    self.sets_arms_comp = 0
    self.sets_cardio_comp = 0

    def calc(self, workouts, timeframe, tag):
      # TODO
      pass
