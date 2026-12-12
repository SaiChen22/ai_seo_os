"""One public metadata check per shortlisted upstream. No account, source downloads or execution."""
from datetime import datetime,timezone
from pathlib import Path
import json,time
import httpx

REPOS="""BerriAI/litellm QuantumNous/new-api pydantic/pydantic-ai vercel/ai
langchain-ai/langgraph openai/openai-agents-python temporalio/temporal PrefectHQ/prefect
scrapy/scrapy unclecode/crawl4ai microsoft/playwright adbar/trafilatura
huggingface/sentence-transformers MaartenGr/BERTopic scikit-learn-contrib/hdbscan
GoogleChrome/lighthouse withastro/astro vercel/next.js umami-software/umami matomo-org/matomo
langfuse/langfuse mlflow/mlflow microsoft/copilot-sdk openai/openai-python""".split()

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'artifacts/evidence'/datetime.now(timezone.utc).strftime('upstreams-%Y%m%dT%H%M%S.jsonl')
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as f, httpx.Client(timeout=9,trust_env=False) as client:
        for repo in REPOS:
            url='https://api.github.com/repos/'+repo
            row=dict(at=datetime.now(timezone.utc).isoformat(),source=url,
                     confidence='Selected public metadata only, no security or license certification')
            try:
                r=client.get(url)
                row['status']=r.status_code
                if r.status_code==200:
                    raw=r.json()
                    row['fields']={k:raw[k] for k in ['html_url','pushed_at','archived','license']}
            except httpx.HTTPError as e:
                row['error']=type(e).__name__
            print(json.dumps(row),file=f,flush=True)
            if row.get('status') in (403,429) or 'error' in row:
                break
            time.sleep(1)
