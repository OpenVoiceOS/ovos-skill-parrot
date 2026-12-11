from unittest import TestCase
from unittest.mock import MagicMock

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_skill_parrot import ParrotSkill


class TestGuiForEverySession(TestCase):
    def setUp(self):
        self.skill = ParrotSkill(bus=FakeBus(), skill_id="test.parrot")
        self.skill.speak_dialog = MagicMock()
        self.skill.gui = MagicMock()
        self.msg = Message("start", {}, {"session": Session("satellite").serialize()})

    def test_start_shows_page_for_non_default_session(self):
        self.skill.handle_start_parrot_intent(self.msg)
        self.skill.gui.show_page.assert_called_once_with("parrot", override_idle=True)

    def test_stop_releases_gui_for_non_default_session(self):
        self.skill.handle_start_parrot_intent(self.msg)
        self.skill.gui.release.reset_mock()
        self.skill.handle_stop_parrot_intent(self.msg)
        self.skill.gui.release.assert_called_once_with()
