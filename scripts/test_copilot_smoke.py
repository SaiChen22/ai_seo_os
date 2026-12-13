"""Offline checks for the optional SDK probe. No real client is constructed."""
from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock

from .copilot_smoke import Reply, verify


class SmokeTest(IsolatedAsyncioTestCase):
    def setUp(self):
        self.client = AsyncMock()
        self.client.get_auth_status.return_value.is_authenticated = True
        self.allowance = SimpleNamespace(
            remaining_percentage=50, entitlement_requests=2, used_requests=1,
            overage_allowed_with_exhausted_quota=False,
        )
        self.client.rpc.account.get_quota.return_value.quota_snapshots = {
            "premium_interactions": self.allowance
        }

    async def test_gate(self):
        for overage, used in [(True, 1), (None, 1), (False, 2)]:
            self.allowance.overage_allowed_with_exhausted_quota = overage
            self.allowance.used_requests = used
            with self.assertRaises(PermissionError):
                await verify(self.client, ".")
        self.client.rpc.account.get_quota.return_value.quota_snapshots = {}
        with self.assertRaises(PermissionError):
            await verify(self.client, ".")
        self.client.create_session.assert_not_called()

    async def test_single_request(self):
        session = self.client.create_session.return_value
        session.send_and_wait_typed.return_value = Reply(result="ok")
        self.assertEqual((await verify(self.client, ".")).result, "ok")
        session.send_and_wait_typed.assert_awaited_once()
        session.disconnect.assert_awaited_once()

    async def test_disconnect_on_failure(self):
        session = self.client.create_session.return_value
        session.send_and_wait_typed.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            await verify(self.client, ".")
        session.disconnect.assert_awaited_once()
