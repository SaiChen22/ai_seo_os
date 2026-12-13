"""Optional development check using the official Copilot SDK. Offline by default."""
import argparse
import asyncio
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Reply(BaseModel):
    model_config = ConfigDict(extra="forbid")
    result: Literal["ok"]


async def verify(client, directory):
    from copilot.rpc import AccountGetQuotaRequest, PermissionDecisionReject

    if not (await client.get_auth_status()).is_authenticated:
        raise PermissionError("Sign-in required")
    quota = await client.rpc.account.get_quota(AccountGetQuotaRequest())
    allowance = quota.quota_snapshots.get("premium_interactions")
    if not (allowance and allowance.overage_allowed_with_exhausted_quota is False
            and allowance.remaining_percentage > 0
            and allowance.entitlement_requests > allowance.used_requests >= 0):
        raise PermissionError("Included allowance with overage disabled is required")

    session = await client.create_session(
        model="auto", working_directory=directory, enable_config_discovery=False,
        permissions={"on_request": lambda *_: PermissionDecisionReject()},
        tools={"available_tools": []}, mcp={"servers": {}, "enable_apps": False},
    )
    try:
        return await session.send_and_wait_typed(
            'Return {"result":"ok"}.', Reply, max_tool_turns=1, timeout=30
        )
    finally:
        await session.disconnect()


async def live_check():
    os.environ.setdefault("COPILOT_CLI_EXTRACT_DIR", str(Path(__file__).resolve().parents[1] / ".copilot-runtime"))
    os.environ["COPILOT_SKIP_CLI_DOWNLOAD"] = "1"
    from copilot import CopilotClient, RuntimeConnection

    with TemporaryDirectory() as directory:
        runtime = RuntimeConnection.for_spawned_stdio(base_directory=directory, working_directory=directory)
        async with CopilotClient(mode="empty", github={"use_logged_in_user": True}, runtime=runtime) as client:
            return await verify(client, directory)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--live", action="store_true", help="Send one authorized prompt using included capacity")
    if parser.parse_args().live:
        print(asyncio.run(asyncio.wait_for(live_check(), timeout=60)).result)
    else:
        print("Offline. No client started. A live check requires explicit approval and --live.")
