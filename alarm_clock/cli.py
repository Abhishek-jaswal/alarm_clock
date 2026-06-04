from alarm_clock.managers import AlarmManager


class AlarmCLI:

    def __init__(self):
        self.manager = AlarmManager()

    def run(self):
        self.manager.start()

        try:
            while True:
                self._show_menu()

                choice = input(
                    "\nEnter your choice: "
                ).strip()

                if choice == "1":
                    self._add_alarm()

                elif choice == "2":
                    self._list_alarms()

                elif choice == "3":
                    self._delete_alarm()

                elif choice == "4":
                    print("Exiting...")
                    break

                else:
                    print("Invalid option.")

        finally:
            self.manager.stop()

    def _show_menu(self):
        print("\n" + "=" * 40)
        print("ALARM CLOCK")
        print("=" * 40)
        print("1. Add Alarm")
        print("2. List Alarms")
        print("3. Delete Alarm")
        print("4. Exit")

    def _add_alarm(self):
        try:
            time_str = input(
                "Enter time (HH:MM or HH:MM:SS): "
            ).strip()

            alarm = self.manager.add_alarm(time_str)

            print(
                f"Alarm #{alarm.id} created for "
                f"{alarm.alarm_time.strftime('%H:%M:%S')}"
            )

        except ValueError as exc:
            print(exc)

    def _list_alarms(self):

        alarms = self.manager.list_alarms()

        if not alarms:
            print("No alarms found.")
            return

        print("\nCurrent Alarms")
        print("-" * 60)

        for alarm in alarms:

            status = (
                "Triggered"
                if alarm.triggered
                else "Pending"
            )

            print(
                f"ID={alarm.id} | "
                f"Time={alarm.alarm_time.strftime('%H:%M:%S')} | "
                f"Status={status}"
            )

    def _delete_alarm(self):
        try:
            alarm_id = int(
                input("Enter alarm ID: ")
            )

            deleted = self.manager.delete_alarm(
                alarm_id
            )

            if deleted:
                print("Alarm deleted.")
            else:
                print("Alarm not found.")

        except ValueError:
            print("Please enter a valid ID.")