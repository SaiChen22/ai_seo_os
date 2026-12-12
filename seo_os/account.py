"""GitHub Copilot SDK entitlement probe. No prompts, tokens or identity fields in output."""
import asyncio
from datetime import datetime, timezone
import json
import os
from .paths import ROOT, EVIDENCE

os.environ['COPILOT_CLI_EXTRACT_DIR'] = str(ROOT/'.copilot-runtime')
os.environ['COPILOT_SKIP_CLI_DOWNLOAD']='1'


async def probe(client):
    auth = await client.get_auth_status()
    record = dict(at=datetime.now(timezone.utc).isoformat(),authenticated=auth.is_authenticated,
                  auth_type=auth.auth_type, source='official SDK auth.getStatus, list_models, account.getQuota')
    if auth.is_authenticated:
        from copilot.rpc import AccountGetQuotaRequest
        try:
            record['models']=[m.id for m in await client.list_models()]
        except Exception as e:
            record['model_error']=type(e).__name__
        try:
            q=await client.rpc.account.get_quota(AccountGetQuotaRequest())
            record['quota']={k:dict(remaining=v.remaining_percentage,overage_allowed=v.overage_allowed_with_exhausted_quota,
                                  entitlement=v.entitlement_requests,used=v.used_requests)
                             for k,v in q.quota_snapshots.items()}
        except Exception as e:
            record['quota_error']=type(e).__name__
    return record


def make_client(directory):
    from copilot import CopilotClient, RuntimeConnection
    return CopilotClient(mode='empty',github={'use_logged_in_user':True},
        runtime=RuntimeConnection.for_spawned_stdio(base_directory=directory,working_directory=directory))


async def main():
    import tempfile
    with tempfile.TemporaryDirectory() as directory:
        async with make_client(directory) as client:
            record=await probe(client)
        print(json.dumps(record,indent=2))
        EVIDENCE.mkdir(parents=True, exist_ok=True)
        out=EVIDENCE/datetime.now(timezone.utc).strftime('account-%Y%m%dT%H%M%SZ.json')
        with out.open('x') as f:
            json.dump(record,f,indent=2)


if __name__=='__main__':
    asyncio.run(asyncio.wait_for(main(),45))
