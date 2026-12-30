from threading import Condition


class TrainingControl:
    def __init__(self):
        self._condition = Condition()
        self._paused = False
        self._step_permits = 0

    def pause(self):
        with self._condition:
            self._paused = True

    def resume(self):
        with self._condition:
            self._paused = False
            self._step_permits = 0
            self._condition.notify_all()

    def step(self):
        with self._condition:
            if not self._paused:
                return False
            self._step_permits += 1
            self._condition.notify_all()
            return True

    def wait_if_paused(self):
        with self._condition:
            while self._paused and self._step_permits == 0:
                self._condition.wait()

            if self._paused:
                self._step_permits -= 1

    def snapshot(self):
        with self._condition:
            return {
                "paused": self._paused,
                "step_permits": self._step_permits,
            }
