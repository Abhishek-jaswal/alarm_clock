import threading
import time as time_module
from datetime import datetime

from alarm_clock.models import Alarm


class AlarmManager:
    """
    Responsible for:
    - Creating alarms
    - Listing alarms
    - Deleting alarms
    - Monitoring alarms in background
    """

    def __init__(self):
        self._alarms = []
        self._next_id = 1

        self._lock = threading.Lock()

        self._stop_event = threading.Event()

        self._monitor_thread = threading.Thread(
            target=self._monitor_alarms,
            daemon=True
        )

    def start(self):
        self._monitor_thread.start()

    def stop(self):
        self._stop_event.set()
        self._monitor_thread.join(timeout=2)

    def add_alarm(self, time_str: str) -> Alarm:
        """
        Accepts:
        HH:MM
        HH:MM:SS
        """

        alarm_time = self._parse_time(time_str)

        with self._lock:
            alarm = Alarm(
                id=self._next_id,
                alarm_time=alarm_time
            )

            self._alarms.append(alarm)
            self._next_id += 1

        return alarm

    def list_alarms(self):
        with self._lock:
            return list(self._alarms)

    def delete_alarm(self, alarm_id: int) -> bool:
        with self._lock:
            for alarm in self._alarms:
                if alarm.id == alarm_id:
                    self._alarms.remove(alarm)
                    return True

        return False

    def _parse_time(self, time_str):
        formats = ["%H:%M", "%H:%M:%S"]

        for fmt in formats:
            try:
                return datetime.strptime(time_str, fmt).time()
            except ValueError:
                continue

        raise ValueError(
            "Invalid time format. Use HH:MM or HH:MM:SS"
        )

    def _monitor_alarms(self):
        while not self._stop_event.is_set():

            now = datetime.now().time()

            with self._lock:
                for alarm in self._alarms:

                    if alarm.triggered:
                        continue

                    if (
                        now.hour == alarm.alarm_time.hour
                        and now.minute == alarm.alarm_time.minute
                        and now.second == alarm.alarm_time.second
                    ):
                        print(
                            f"\n🔔 ALARM #{alarm.id} "
                            f"triggered at "
                            f"{alarm.alarm_time.strftime('%H:%M:%S')}"
                        )

                        alarm.triggered = True

            time_module.sleep(1)