import json
from unittest import TestCase

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_skill_parrot import ParrotSkill

SKILL_ID = "test.parrot"
START = f"{SKILL_ID}:start_parrot.intent"
STOP_INTENT = f"{SKILL_ID}:stop_parrot.intent"
STOP = f"{SKILL_ID}.stop"
DEACTIVATE = f"{SKILL_ID}.deactivate"


class TestGuiForEverySession(TestCase):
    """The GUI frames parrot puts on the bus, and the session of each one.

    ovos-gui picks the screen from ``context.session.session_id``, and reads a
    frame with no session as "default", the local device.
    """
    CLOSING = ("mycroft.gui.screen.close", "gui.clear.namespace")

    def setUp(self):
        self.skill = ParrotSkill(bus=FakeBus(), skill_id=SKILL_ID)
        self.frames = []
        self.skill.bus.on("message", self._record)

    def _record(self, frame):
        frame = json.loads(frame)
        session = frame["context"].get("session") or {}
        self.frames.append((frame["type"], session.get("session_id", "default"),
                            frame["data"]))

    def _emit(self, msg_type, session_id):
        self.skill.bus.emit(Message(
            msg_type, {}, {"session": Session(session_id).serialize()}))

    def _parroting(self, session_id):
        return self.skill.parrot_sessions[session_id]["parrot"]

    def _closing_frames(self):
        return [(t, sid) for t, sid, _ in self.frames if t in self.CLOSING]

    def _end_satellite(self, msg_type):
        """Parrot runs in both sessions, then msg_type ends the satellite one."""
        self._emit(START, "default")
        self._emit(START, "satellite")
        self.frames.clear()
        self._emit(msg_type, "satellite")
        self.assertFalse(self._parroting("satellite"))
        self.assertTrue(self._parroting("default"))

    def test_page_goes_to_the_satellite(self):
        self._emit(START, "satellite")
        shown = [(sid, data["page_names"]) for t, sid, data in self.frames
                 if t == "gui.page.show"]
        self.assertEqual(shown, [("satellite", ["parrot"])])

    @pytest.mark.xfail(strict=True, raises=AssertionError,
                       reason="ovos-skill-parrot#187")
    def test_satellite_stop_intent_leaves_the_local_screen(self):
        self._end_satellite(STOP_INTENT)
        self.assertEqual(self._closing_frames(),
                         [("gui.clear.namespace", "satellite")])

    @pytest.mark.xfail(strict=True, raises=AssertionError,
                       reason="ovos-skill-parrot#187")
    def test_satellite_stop_leaves_the_local_screen(self):
        self._end_satellite(STOP)
        self.assertEqual(self._closing_frames(),
                         [("gui.clear.namespace", "satellite")])

    @pytest.mark.xfail(strict=True, raises=AssertionError,
                       reason="ovos-skill-parrot#187")
    def test_satellite_deactivate_leaves_the_local_screen(self):
        self._end_satellite(DEACTIVATE)
        self.assertEqual(self._closing_frames(),
                         [("gui.clear.namespace", "satellite")])

    def test_local_stop_closes_the_local_screen(self):
        for msg_type in (STOP_INTENT, STOP, DEACTIVATE):
            with self.subTest(msg_type):
                self._emit(START, "default")
                self.frames.clear()
                self._emit(msg_type, "default")
                self.assertFalse(self._parroting("default"))
                self.assertEqual(self._closing_frames(),
                                 [("gui.clear.namespace", "default"),
                                  ("mycroft.gui.screen.close", "default")])
