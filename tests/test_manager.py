from alarm_clock.managers import AlarmManager


def test_add_alarm():

    manager = AlarmManager()

    alarm = manager.add_alarm("12:30")

    assert alarm.id == 1


def test_list_alarm():

    manager = AlarmManager()

    manager.add_alarm("10:00")

    alarms = manager.list_alarms()

    assert len(alarms) == 1


def test_delete_alarm():

    manager = AlarmManager()

    alarm = manager.add_alarm("09:00")

    deleted = manager.delete_alarm(alarm.id)

    assert deleted is True


def test_delete_non_existing_alarm():

    manager = AlarmManager()

    assert manager.delete_alarm(999) is False